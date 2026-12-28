# Steps: separate customers, safe workers, and lasting deletion

Step-by-step procedures for [DATA-18](tests-data.md), [DATA-19](tests-data.md), DATA-05, and DATA-09. The examples use PostgreSQL. Run everything on a copy with made-up customers.

## Contents

- DATA-18: Tenant isolation under connection pooling
- DATA-19: Worker lease and overwrite testing
- Changing a live table
- Deletion that lasts

## DATA-18: Tenant isolation under connection pooling

Goal: a database connection shared by many requests never carries one customer's identity into another customer's request.

1. **Find the pooler and its mode.** It may be a separate program such as PgBouncer, part of the host, or a pool inside the app. In transaction mode, one connection serves a different client after each transaction, and session settings, session advisory locks, and `LISTEN` do not work there.
2. **Check who the app is to the database.** Superusers and roles with `BYPASSRLS` skip row rules, and so does the owner of a table unless the table has `FORCE ROW LEVEL SECURITY`. Run as the app's own user:

   ```sql
   select rolname, rolsuper, rolbypassrls from pg_roles where rolname = current_user;
   select c.relname, pg_get_userbyid(c.relowner) as owner, c.relrowsecurity, c.relforcerowsecurity
   from pg_class c join pg_namespace n on n.oid = c.relnamespace
   where c.relkind in ('r', 'p') and n.nspname = 'public';
   ```

3. **Read how the customer is set.** It must happen inside the transaction and end with it: `SET LOCAL`, or `select set_config('app.tenant_id', $1, true)`, which also takes the value as a parameter. A plain `SET` stays on the connection for the next request. `SET LOCAL` outside a transaction does nothing except warn.
4. **Check what an unset customer does.** After a local setting ends, a custom setting reads as empty text, not null. A rule that lets rows through when the setting is empty, or a row with an empty owner, then matches. With no customer set, every table must return nothing.
5. **If each customer has a schema,** take its name from a fixed list and never build it from the request. The same rule holds for `search_path`: set it for the transaction only.
6. **Look for keys that skip the rules.** A key such as the Supabase secret key, formerly `service_role`, is meant for backend code that does its own checks. Where it answers a user's request, find the line in each query that limits it to that customer. No line is a P0 finding.
7. **Run them together.** Through the real pooler, in production's mode, send many requests for two customers over fewer connections than requests. Make some fail halfway and cancel others. Each answer may hold only its own customer's rows.
8. **Prove the test can fail.** In a throwaway copy, change the local setting to a plain `SET` and run step 7 again. If it still passes, the requests are not sharing connections.

Repeat steps 3 and 7 for background jobs, exports, and reports, because they often use another connection.

## DATA-19: Worker lease and overwrite testing

Goal: a worker that was slow, paused, or restarted cannot overwrite newer work.

1. **List what runs in the background,** how a worker claims a job (`SELECT ... FOR UPDATE SKIP LOCKED`, a queue, a lock with an expiry), and how long the claim lasts.
2. **Outlive the claim.** Pause a worker for longer than that, for example in a debugger or with a test hook. Let a second worker take and finish the job. Then wake the first.
3. **Look at the late write.** The store that receives it must refuse it. A lock that expired cannot do that, because the first worker does not know. What works is a number that goes up with each claim, sent with the write, and compared by the store.
4. **Start two copies of one job** in the same second. One runs. The other stops or waits.
5. **Check the locks fit the pooler.** A session advisory lock does not work through a transaction pooler. Use `pg_advisory_xact_lock`, which ends with the transaction.
6. **Copied out, changed, saved back.** Where a file or a small database is copied to local disk, changed, and uploaded again, do that from two processes at once. The second save must be refused (a version check) or merged. If the last one wins without a word, data is lost.

## Changing a live table

For DATA-05 and OPS-10. During a rollout, old and new code run at the same time on one database.

1. **Add.** Add the new column or table, empty and optional. Old code does not notice.
2. **Fill.** Copy the data over in small batches while both versions run. New code writes both places.
3. **Check.** Compare old and new until they agree.
4. **Remove.** Take the old column away in a later release, once no running version and no rollback target reads it.

On the way:

- Set `lock_timeout`, so that a migration that cannot get its lock gives up instead of queueing every request behind it.
- On a busy PostgreSQL table use `CREATE INDEX CONCURRENTLY`. It cannot run inside a transaction, so your migration tool may need a setting. If it fails or is timed out, it leaves an invalid index that slows writes and helps nothing. Drop it and try again:

  ```sql
  select indexrelid::regclass from pg_index where not indisvalid;
  ```

- Test both directions: old code reading what new code wrote, and new code reading old rows.

## Deletion that lasts

For DATA-09 and OPS-04.

1. Delete a test customer, then search every store: database, search index, vector store, caches, files, logs, analytics, and vendors.
2. Look in the audit trail. It should say that a record was deleted, when, and by whom, by ID and without the personal data. Where entries are chained by hash, deleting one breaks the chain, so personal data must never have been in them.
3. Try to bring the person back: repeat an old import, a sync, a queued job, and a saved API request.
4. Restore a backup from before the deletion into a separate place. The list of deletions must be applied again before anyone uses that copy. Keep that list outside the backup, because the backup does not know about later deletions.

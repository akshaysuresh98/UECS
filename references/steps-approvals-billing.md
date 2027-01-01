# Steps: approvals, outside changes, and spending

Step-by-step procedures for [AI-36](tests-ai-agents.md), [AI-37](tests-ai-agents.md), [COST-15](tests-cost-architecture.md), and the limits in AI-21. Run them in staging with test accounts at each provider.

## Contents

- AI-36: Approval binding and approval screen testing
- AI-37: Outside change with an unknown result
- COST-15: Spend reservation and separate ledgers

## AI-36: Approval binding and approval screen testing

Goal: a person's yes covers exactly one action, once, for a limited time, and there is a working place to give it.

1. **Find the screen.** Sign in to the live or staging product as an approver, open the waiting request, and approve it. If nobody can do that, the feature is not ready: requests queue forever, or someone switches the check off. With no screen, the action must be refused, not allowed.
2. **Check who can approve.** Try as the agent, with the agent's sign-in, as the person who asked, as a user of another customer, and signed out. Each must be refused.
3. **Read what the person sees.** It must show the real action: who it reaches, what changes, how many, and the most it can cost. A summary written by the agent is not enough.
4. **Change the action after the yes.** Edit the recipient, the amount, the number of records, or one hidden argument. The run must be refused.
5. **Use it twice.** Send the same approval again, and send it twice at the same moment. One run. The change from "approved" to "used" has to be a single step in the database, such as an update that only matches while the status is still "approved".
6. **Let it expire.** Wait past the limit, then try. Also withdraw an approval before it is used.
7. **Break the store.** Make the approval check fail or time out. The action must not run (SEC-21).

The simplest design stores the exact action on the server, shows that, and runs that. The agent sends only its ID. If you compare fingerprints of the action instead, both sides must write it out in the same way first. RFC 8785 describes one way for JSON, with two traps: numbers follow the limits of ordinary floating point, so send large IDs and money as text, and it does not normalise Unicode.

## AI-37: Outside change with an unknown result

Goal: when another system does not answer, nothing is sent twice and nobody's edit is lost.

1. **List each call that changes something outside:** send, create, update, charge, delete. For each one, look up whether the provider supports an idempotency key, a conditional update, or neither.
2. **Lose the answer.** Put a proxy between you and the provider's test system. Let the request through, then drop the reply.
3. **Read the status.** The action must be marked as unknown, not failed. "Failed" invites a retry.
4. **Check the way out.** With an idempotency key that the provider honours, a retry with the same key is safe. Without one, look the record up first. If you still cannot tell, a person decides. Nothing retries by itself.
5. **Edit in between.** Let the agent read a record, change that record by hand at the provider, then let the agent write. Only the fields that it meant to change may change, and the clash must be seen: use the provider's version check where there is one. Where there is none, read again just before the write. That narrows the gap and does not close it, so record both values.
6. **Limit the fields.** Try to make the agent write a field outside its list. It must be refused in code.

## COST-15: Spend reservation and separate ledgers

Goal: many jobs at once cannot spend past a limit, and customers pay only for what they agreed to.

1. **Set a budget for one job, then start twenty at once.** Money is held before each paid call. Jobs that find nothing left stop with a clear reason.
2. **Finish, fail, and crash.** On success, the hold becomes the real cost and the rest goes back. On failure, it goes back. After a crash, something must find and release old holds. Confirm how long that takes.
3. **Dodge the limit.** Change, repeat, and leave out the run ID that the caller sends. Limits for the account, per hour and per day, must still hold (AI-21).
4. **Start from zero.** A new workspace spends nothing until someone sets a limit.
5. **Restart halfway.** Stop a job with several paid steps after the first, then restart it. The first step is not bought again (CORE-13).
6. **Compare two records:** what you paid suppliers, and what you charge the customer. Your own bugs, retries, and cached answers belong only in the first. Explain every difference.
7. **Check the sums.** Keep money and credits as whole numbers of the smallest unit you bill, or as exact decimals, never as floating point (CORE-17).

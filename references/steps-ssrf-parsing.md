# Steps: fetching addresses, comparing text, and reading input safely

Step-by-step procedures for [SEC-43](tests-security.md), [SEC-45](tests-security.md), and the parser part of SEC-15 and SEC-27. Run them in staging, against test servers that you own.

## Contents

- SEC-43: Server-side fetch protection at connection time
- SEC-45: Text normalisation and look-alike testing
- Limits on what a parser will accept

## SEC-43: Server-side fetch protection at connection time

Goal: whatever address someone supplies, your server never connects to anything internal. Checking the text of an address is not enough, because a name can point somewhere else a second later.

1. **List every fetch that outsiders can steer:** webhooks you send, link previews, imports from a URL, avatars, PDF and screenshot makers, AI tools that open pages, and single sign-on metadata.
2. **Try each internal target directly:** `127.0.0.1`, `localhost`, `0.0.0.0`, `169.254.169.254` (cloud metadata), private ranges, `[::1]`, and your own internal host names.
3. **Try the same targets in disguise:** the IPv6 form of an IPv4 address (`[::ffff:169.254.169.254]`), the translated form (`[64:ff9b::a9fe:a9fe]`), and decimal, octal, and hexadecimal spellings. Do not rely on one library call. Python's `ipaddress` reports the translated form as a public address, so refuse that range by name.
4. **Try a name with two answers.** Point a test name that you own at one public and one internal address. Every address behind the name must pass, not only the first.
5. **Try a name that changes.** Give your test name a very short lifetime. Answer the first lookup with a public address and the next with an internal one (DNS rebinding). The server must connect to the address that it checked, and still use the original name for the certificate and the `Host` header.
6. **Try redirects.** Have your test server redirect to an internal address. Following redirects should be off, or each hop checked from the start.
7. **Check the way out.** An `HTTP_PROXY` setting in the environment can send the request through a proxy that has other rights. Confirm which proxy is used, and that the proxy refuses internal targets too.
8. **Limit the rest:** only `http` and `https`, only the ports you need, a total time limit, and a size limit counted after decompression.
9. **Look at the answer.** The error must not say whether an internal address was open, closed, or slow, because that alone maps your network.

Where you can, also block internal addresses at the network, so that one missed check is not enough.

## SEC-45: Text normalisation and look-alike testing

Goal: text that a person or a system treats as the same cannot pass a check as something different.

1. **Find each comparison that protects something:** unique user names, blocked words and domains, allow-lists, duplicate checks, file paths, and permission names.
2. **Send pairs that mean the same:** upper and lower case; full-width and normal letters; an accented letter as one character and as two; the same text with an invisible character inside.
3. **Check the order.** Normalise first, then compare, and act on the same value that was compared. If the check sees one form and the file system or database sees another, the check can be passed.
4. **Choose the form with care.** NFC keeps the text as it was meant. NFKC also folds full-width letters and some symbols, which suits comparing names, but it changes meaning in ordinary text, so store what the person typed next to the form used to compare.
5. **Test look-alikes separately.** Normalising does not touch them: a Cyrillic "а" stays Cyrillic under NFKC. Compare names with the Unicode confusables data (UTS 39), or allow one alphabet per name. The compared form is for matching only, never for showing or storing.
6. **Test paths.** Send `../`, a full-width `．．／`, a null byte, a very long name, and names that differ only by case on a system that ignores case. Resolve the final path, then confirm that it is still inside the allowed folder. Do the same for every entry in an uploaded archive (SEC-29).

## Limits on what a parser will accept

For SEC-15 and SEC-27.

| Send | A pass looks like |
|---|---|
| XML with an external entity that points at a file, and one with entities nested many levels deep | Entities are switched off; nothing is read or expanded |
| JSON nested thousands of levels deep, or with a million keys | Refused by a depth or key limit before the server slows down |
| A small compressed file that expands enormously | Stopped by a limit on the bytes that come out, counted while it unpacks |
| A long run of one character to each regular expression that sees outside input | Time grows in line with the length, or a time limit stops it |
| A body sent one byte at a time | Cut off at a total time limit that new bytes do not restart |

Write down the size limit at each layer: CDN, web server, app, parser, and database. The outer one should be the smallest, or the inner ones do the work of refusing. Endpoints for bulk uploads get their own, larger, limit and not a raised limit for everything.

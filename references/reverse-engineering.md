# Authorized reverse engineering and system discovery

Tool documentation does not grant target permission. Confirm target, ownership/authorization, methods, data handling, environment, time window, limits, and prohibited actions. Do not infer permission from access to a URL, binary, device, account, or network.

Do not bypass access controls, evade monitoring/rate limits, extract credentials, exfiltrate sensitive data, replay live traffic without permission, or copy protected source/assets. If unclear, limit work to public docs, user-provided artifacts, or public interfaces intended for general access.

## Investigation

1. State question and minimum evidence needed.
2. Record target/version/date/environment, authorization, and excluded actions.
3. Map actors, inputs, outputs, dependencies, interfaces, data, and trust boundaries.
4. Start with low-impact observation of normal behavior.
5. Record routes, screens, schemas, events, errors, permissions, and state changes.
6. Prefer static inspection where sufficient. For binaries, record provenance/hash, use a copy, and isolate analysis.
7. Use instrumentation/traffic inspection only when permitted, with test accounts/synthetic data; control egress and avoid live effects.
8. Separate observed behavior from inference; cross-check material findings.
9. If authorized implementation is requested, independently implement documented behavior; do not copy protected assets.
10. Verify compatibility and report uncertainty, limitations, and untested paths.

| Artifact | Low-impact starting point |
|---|---|
| Web product | Public docs and permitted browser inspection |
| API | Official docs and authorized test calls |
| Mobile app | User-provided test build and static inspection |
| Desktop/binary | Hash, metadata, format, static analysis |
| Protocol/file format | Published spec and test captures |
| Workflow | Traces and synthetic inputs |
| Open source | Public docs/source within authorized scope |

Tool-specific cautions: analyse untrusted binaries in an isolated VM; install an interception CA (mitmproxy) only on test devices and remove it afterwards; captures (Wireshark, mitmproxy) can hold credentials and personal data, so sanitize before sharing; decompiler output (JADX, Ghidra) is approximate.

Evidence labels: Observed, Documented, Reproduced, Inferred, Unknown, Not tested. Decompilation can be incomplete. Choose only needed tools: Ghidra, JADX, Playwright, mitmproxy, Wireshark, or Frida; check current versions/advisories. Do not install the whole list.

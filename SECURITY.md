# Security policy

UECS is a set of instructions and four small Python scripts that an agent can read and run on your machine. That makes a mistake here worth reporting.

## What to report

- Text in this repository that could make an agent act outside its permissions, leak data, or skip a safety check.
- A script that writes, runs, or sends something it should not.
- A test procedure that is unsafe to follow as written, or advice that would leave a system open to attack.

## How to report

Use **Security > Report a vulnerability** in this repository. It opens a private report that only the maintainer can read. If that button is missing, open an issue that says only that you have a security report, with no details, and the maintainer will arrange a private channel.

Please do not include real secrets or personal data. Fixes go into the `main` branch; older versions are not patched.

## Before you install

Read `SKILL.md` and the scripts first, as you should with any skill. The scripts use only the Python standard library. Only `scripts/check_sources.py` uses the network: it opens the links in the source register, and it runs only when you start it.

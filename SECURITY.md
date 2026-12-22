# Security policy

This repository is an index that points to papers and software artifacts. It holds no research code and no research data; its only code is the script that checks the index and the tests, and it runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- A workflow in `.github/workflows/` that executes untrusted input or has more permission than it needs.
- A link in the index that leads somewhere other than the paper or software it names.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/ulissesflores-research/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (the published papers under `papers/`) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the current main branch is maintained, and only for the issues above.

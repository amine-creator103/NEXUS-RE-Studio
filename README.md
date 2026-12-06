# NEXUS RE Studio

> **Repository status: pre-release preparation.** The current application source, tests and installers have not yet been uploaded. This repository currently contains project metadata, copyright, security and release preparation documents. No downloadable or verified release is available yet.

NEXUS RE Studio Free 0.1.0 Alpha is described as a desktop workbench for local ELF and PE static analysis, with format identification, image metadata, disassembly, strings, hex navigation and SQLite project storage. These capabilities are not independently verified here.

## Intended source workflow

Once the complete source and tests are uploaded, use Python 3.11 or later with compatible native wheels.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[test]'
.venv/bin/python -m nexus.app.main
.venv/bin/python -m pytest
.venv/bin/ruff check .
```

On Linux/X11, the Qt xcb plugin requires system XCB libraries. The intended application workflow is to create a project, use File → Import Binary, select a function to navigate disassembly and hex views, and reopen the original target after SHA-256 verification.

## Licensing and security

Copyright © 2026 Amine Elouali. All rights reserved. Third-party components retain their own licenses.

See [Copyright](COPYRIGHT.txt), [proprietary rights notice](LICENSE.txt), [Security policy](SECURITY.md), [dependency notices](THIRD_PARTY_NOTICES.txt), [draft release notes](RELEASE_NOTES.md) and [release checklist](RELEASE_CHECKLIST.md).

Public repository visibility does not grant an open-source license. Source, CI and installer verification must be completed before distribution.

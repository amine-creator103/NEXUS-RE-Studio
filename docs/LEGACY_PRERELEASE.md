# Legacy Tkinter Free 0.1.0 Alpha — draft prerelease

**Not the current PySide6 application. Not production-ready.**

This archive contains the earlier Tkinter desktop prototype for authorized local static analysis. It provides basic ELF/PE metadata, bounded hex and string inspection, SHA-256, ZIP member listing, optional objdump disassembly and JSON reports. No decompiler, AI, MCP, persistent project database or Professional edition is included.

## Evidence

- Linux CI: [run 47622837259](https://github.com/amine-creator103/NEXUS-RE-Studio/actions/runs/47622837259), successful.
- Validated source revision: 2b549da3d3df00153464906bc9bf32988a4a7bd4.
- Native Windows packages, comprehensive security review, legal review and code signing remain outstanding.
- Native parsing and disassembly are not fully sandboxed. Use a VM for unknown inputs.

## Target platforms

Linux and Windows only.

## Assets

Download the Linux .run installer and SHA256SUMS.txt together. Verify the checksum before running the installer. Python 3.10+ and Tkinter are required; objdump is optional. The installer defaults to a separate user-level legacy directory and refuses to overwrite an existing destination. See the archived package README for details.

Copyright © 2026 Amine Elouali. All rights reserved. Third-party components retain their licenses. Review distribution rights and security findings before publishing this draft.

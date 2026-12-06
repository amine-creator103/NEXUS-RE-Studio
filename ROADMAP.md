# Development roadmap — quality before speed

Copyright © 2026 Amine Elouali. All rights reserved.

The archived Tkinter prototype is not the current PySide6 product. This roadmap describes intended work, not released features. Each gate requires evidence and a recoverable checkpoint.

| Phase | Scope | Acceptance evidence |
| --- | --- | --- |
| 0 | Import and review current source, verify licenses and build environment | Secret scan, source inventory, reproducible environment |
| 1 | Qt desktop foundation, ELF/PE, hashes, strings, hex, disassembly, projects | Known benign fixtures, integration and GUI tests |
| 2 | Functions, cross-references, control/call graphs, genuine decompilation | Engine comparisons, documented heuristics |
| 3 | Mach-O, installers, archives, Android, managed, web, Python, firmware | Per-format capability matrix, bounded read-only operations |
| 4 | Optional AI and Ghidra/REA MCP | Verified APIs, opt-in external data transfer, timeout and failure tests |
| 5 | Free and Professional editions, signed offline entitlements | Edition boundary tests, no private signing key in client |
| 6 | GUI refinement and accessibility | Screenshots, end-to-end workflows, responsive layout |
| 7 | Native Linux, Windows, macOS packaging | Actual artifacts, architecture and installation validation |
| 8 | Architecture, security and code review | Documented findings and regression fixes |
| 9 | Comprehensive QA and measured performance | Reproducible results per platform and edition |
| 10 | Release candidate review | Traceability and no unresolved release-blocking defects |
| 11 | Release | Owner-approved distribution terms, verified checksums and notes |

Never execute imported target files automatically. Never publish secrets, private binaries or unverified production claims. Development remains incremental; time and token efficiency must not compromise quality.

# NEXUS RE Studio — Free Alpha 0.1.0

Local desktop reverse-engineering workbench, for authorized static analysis. No account or cloud required. Python 3.10+ and Tkinter. GNU binutils or LLVM objdump optional for native disassembly.

## Linux Mint / Ubuntu

Install prerequisites if missing: `sudo apt install python3 python3-tk binutils`.
Run the downloaded installer with `bash NEXUS-RE-Studio-Free-0.1.0-alpha-linux.run`. The default installation directory is `$HOME/.local/share/nexus-re-studio-alpha`; no root privileges required. Then run `~/.local/share/nexus-re-studio-alpha/launch.sh`.
Alternatively unzip the source archive and run `./launch.sh`.
The installer accepts `--prefix /path/to/new-directory`. It refuses an existing destination. Uninstall by removing the installed directory (your exported reports remain separate).

## Windows

Install Python 3.10+ from python.org with Tcl/Tk and the Python launcher. Unzip the source archive, double-click `launch.bat`. For disassembly, add a compatible GNU or LLVM objdump to PATH. Windows execution has not been tested; there is no native Windows executable or installer in this alpha.

## Actual features

- ELF and PE metadata, section table, architecture and entry point (PE entry is an RVA).
- Read-only SHA-256 hashing, bounded ASCII strings, hex preview and section navigation.
- Static identification of shell `.run` installers, without running or extracting them.
- ZIP/APK/JAR member listing without extraction; signature-only identification of Mach-O, DEX, WASM, ar, gzip, 7z and XZ.
- Optional objdump disassembly on a temporary snapshot of ELF/PE inputs, with time/output limits.
- JSON report export, asynchronous GUI analysis.

## Limitations

64 MiB input limit, 3000 strings, 4096 listed sections/entries, 2 MiB disassembly output and 15-second tool runtime. Extended ELF section counts and many complex variants are not supported. Format labels do not imply a full parser. No decompiler, function/cross-reference graph, debugger, Ghidra/REA MCP, AI, persistent project database or Pro edition yet. No commercial readiness claim. The GUI uses Tkinter rather than the proposed Qt stack because Qt and other requested libraries were unavailable in the build environment. Native parsers are not sandboxed; use a VM for untrusted files. This release does not execute target files.

## Tests

From the extracted directory: `python3 -m unittest discover -s tests -v`. Linux GUI smoke test: `xvfb-run -a python3 -m tests.gui_smoke`. The Linux package was exercised in a temporary installation directory. See TEST_REPORT.txt for observed results.

## Copyright

Copyright © 2026 Amine Elouali. All rights reserved. Third-party components retain their own licenses.

This is the archived Tkinter prototype, not the current PySide6 project. It is not production-ready.

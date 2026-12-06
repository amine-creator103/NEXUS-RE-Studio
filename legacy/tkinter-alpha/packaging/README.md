# Native Windows and macOS builds — archived Tkinter Alpha

Copyright © 2026 Amine Elouali. All rights reserved.

The native packaging workflow builds the existing legacy Tkinter Free prototype, not the missing current PySide6 source. It runs on Windows x64, macOS Intel x86_64 and macOS Apple Silicon arm64 using native GitHub-hosted runners. Build tooling: Python 3.12, pinned PyInstaller 6.22.3, Inno Setup on Windows, and Apple's ditto/hdiutil/pkgbuild tools on macOS.

Expected outputs after successful jobs: Windows portable ZIP and Setup.exe; per-architecture macOS app ZIP, DMG and PKG; SHA-256 manifests. Each includes or accompanies project rights notices. The dependency/license audit for bundled runtimes remains incomplete; these are draft-only development artifacts, not approved distribution packages.

The workflow checks source unit tests, native packaged GUI smoke test on a synthetic file, Windows setup install/uninstall and macOS disk image verification. macOS PKG inspection is not a full installation/upgrade test. Do not claim Windows 10/11 desktop validation solely from Windows Server CI. No Developer ID, notarization or Authenticode credentials are supplied. No ARM Windows or Universal 2 claim.

Assets are attached to the existing draft legacy prerelease only after the build matrix passes. No public publication, overwrite of existing assets, or change to the current product is authorized by this workflow. The release remains gated by the documented security and legal reviews.

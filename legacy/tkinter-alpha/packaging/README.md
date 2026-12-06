# Native Windows builds — archived Tkinter Alpha

Copyright © 2026 Amine Elouali. All rights reserved.

The supported release targets are Linux and Windows only. The native Windows workflow builds the archived Tkinter Free prototype, not the missing current PySide6 source, on a Windows x64 GitHub-hosted runner using Python 3.12, PyInstaller and Inno Setup.

Expected outputs after successful validation: portable ZIP, Setup.exe and SHA-256 manifest. The workflow checks source unit tests, native packaged GUI smoke test, installation and uninstallation. Windows Server CI is not a substitute for Windows 10/11 desktop validation. No commercial code signing or ARM Windows support is claimed. Full bundled dependency and license review remains outstanding.

Validated assets are attached only to the existing draft legacy prerelease, without public publication or overwriting assets. Linux remains covered by its separate validation workflow. Security and legal review gates still apply.

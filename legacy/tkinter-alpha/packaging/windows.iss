; Copyright (c) 2026 Amine Elouali. All rights reserved.
[Setup]
AppId=NEXUS-RE-Studio-Legacy-Alpha
AppName=NEXUS RE Studio Legacy Free Alpha
AppVersion=0.1.0-alpha
AppPublisher=Amine Elouali
AppCopyright=Copyright (c) 2026 Amine Elouali. All rights reserved.
DefaultDirName={localappdata}\Programs\NEXUS-RE-Studio-Legacy
DefaultGroupName=NEXUS RE Studio Legacy
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\native-assets
OutputBaseFilename=NEXUS-legacy-0.1.0-alpha-windows-x64-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\NEXUS-RE-Studio-Legacy.exe
[Files]
Source: "..\dist\NEXUS-RE-Studio-Legacy\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{group}\NEXUS RE Studio Legacy"; Filename: "{app}\NEXUS-RE-Studio-Legacy.exe"

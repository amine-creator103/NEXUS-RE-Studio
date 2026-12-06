# Copyright © 2026 Amine Elouali. All rights reserved.
"""Build and validate native legacy development artifacts; run on the target OS."""
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
NAME = "NEXUS-RE-Studio-Legacy"
DIST = ROOT / "dist"
ASSETS = ROOT / "native-assets"
NOTICE_FILES = ("COPYRIGHT.txt", "LICENSE.txt", "SECURITY.md", "THIRD_PARTY_NOTICES.txt")

def run(*args, timeout=900):
    print("Executing:", *map(str, args), flush=True)
    subprocess.run([str(a) for a in args], cwd=ROOT, check=True, timeout=timeout)

def smoke(executable):
    with tempfile.TemporaryDirectory() as temp:
        marker = Path(temp) / "smoke.txt"
        run(executable, "--smoke-test", marker, timeout=90)
        if marker.read_text(encoding="ascii").strip() != "PASS":
            raise RuntimeError("Packaged GUI test did not produce PASS")

def notices(destination):
    destination.mkdir(parents=True, exist_ok=True)
    for name in NOTICE_FILES:
        shutil.copy2(REPO / name, destination / name)
    py_license = Path(sys.base_prefix) / "LICENSE.txt"
    if not py_license.is_file():
        py_license = Path(sys.base_prefix) / "LICENSE"
    if py_license.is_file():
        shutil.copy2(py_license, destination / "PYTHON-LICENSE.txt")
    (destination / "NOTICE-STATUS.txt").write_text(
        "Draft development build. Complete bundled Python/Tcl/Tk and other "
        "third-party redistribution audit before public publication.\n",
        encoding="utf-8",
    )

def windows():
    if platform.machine().lower() not in ("amd64", "x86_64"):
        raise RuntimeError("Windows x64 runner required")
    run(sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--noupx",
        "--windowed", "--onedir", "--name", NAME, "--paths", ROOT,
        "--version-file", ROOT / "packaging/windows_version.txt",
        ROOT / "packaging/native_entry.py")
    app = DIST / NAME
    notices(app / "notices")
    smoke(app / (NAME + ".exe"))
    shutil.make_archive(str(ASSETS / "NEXUS-legacy-0.1.0-alpha-windows-x64-portable"),
                        "zip", DIST, NAME)
    iscc = shutil.which("ISCC.exe")
    if not iscc:
        iscc = Path(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)")) / "Inno Setup 6" / "ISCC.exe"
    if not Path(iscc).is_file():
        raise RuntimeError("Inno Setup compiler unavailable")
    run(iscc, ROOT / "packaging/windows.iss")
    setup = ASSETS / "NEXUS-legacy-0.1.0-alpha-windows-x64-setup.exe"
    with tempfile.TemporaryDirectory() as temp:
        install = Path(temp) / "installed"
        run(setup, "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/SP-",
            "/DIR=" + str(install), timeout=180)
        smoke(install / (NAME + ".exe"))
        run(install / "unins000.exe", "/VERYSILENT", "/SUPPRESSMSGBOXES",
            "/NORESTART", timeout=180)
        if (install / (NAME + ".exe")).exists():
            raise RuntimeError("Uninstall did not remove executable")
    return "windows-x64"


def main():
    if platform.system() != "Windows":
        raise RuntimeError("Native Windows runner required")
    ASSETS.mkdir(exist_ok=False)
    suffix = windows()
    assets = sorted(p for p in ASSETS.iterdir() if p.is_file())
    expected = 2
    if len(assets) != expected or any(p.stat().st_size == 0 for p in assets):
        raise RuntimeError("Missing native packages")
    manifest = ASSETS / ("SHA256SUMS-" + suffix + ".txt")
    with manifest.open("w", encoding="ascii", newline="\n") as out:
        for asset in assets:
            with asset.open("rb") as f:
                digest = hashlib.file_digest(f, "sha256").hexdigest()
            out.write(f"{digest}  {asset.name}\n")
    print("Native packaging validation passed:", suffix)

if __name__ == "__main__":
    main()

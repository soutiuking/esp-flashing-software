"""Package the executable, corresponding sources and third-party notices."""
import argparse
import hashlib
from importlib import metadata
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

VERSION = "1.0.0"
ROOT = Path(__file__).resolve().parent
SOURCES = ("esp32_flasher.py", "flasher_core.py", "test_flasher.py", "requirements.txt",
           "requirements-lock.txt", "build.ps1", "package_release.py", "README.md",
           "LICENSE", "THIRD_PARTY_NOTICES.md", "CHANGELOG.md", ".gitignore",
           ".gitattributes", ".github/workflows/windows.yml", "licenses/Tcl-license.terms")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exe", type=Path, default=ROOT / "dist" / "ESP32烧录工具.exe")
    args = parser.parse_args()
    if not args.exe.is_file():
        parser.error(f"Executable not found: {args.exe}")
    downloads = ROOT / "downloads"
    downloads.mkdir(exist_ok=True)
    archive = downloads / f"ESP32-Flasher-Windows-x64-v{VERSION}.zip"
    # Exercise the actual frozen child process without touching a serial port.
    check = subprocess.run([str(args.exe.resolve()), "--esptool", "version"],
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", timeout=40)
    if check.returncode or "4.11.0" not in check.stdout:
        raise RuntimeError(f"Frozen esptool check failed: {check.stdout}")
    with tempfile.TemporaryDirectory(prefix="esp32-flasher-package-") as temp:
        root = Path(temp)
        shutil.copy2(args.exe, root / "ESP32烧录工具.exe")
        for name in ("README.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "CHANGELOG.md"):
            shutil.copy2(ROOT / name, root / name)
        for name in SOURCES:
            target = root / "source" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target)
        records = []
        for line in (ROOT / "requirements-lock.txt").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            name, expected = line.split("==")
            dist = metadata.distribution(name)
            if dist.version != expected:
                raise RuntimeError(f"Dependency mismatch: {name} {dist.version} != {expected}")
            records.append(f"{name}=={dist.version}")
            for item in dist.files or ():
                parts = item.parts
                lower = item.name.lower()
                is_notice = lower.startswith(("license", "licence", "copying", "notice", "copyright"))
                is_metadata = lower == "metadata" and any(p.endswith(".dist-info") for p in parts)
                if (is_notice or is_metadata) and ".." not in parts:
                    target = root / "third_party" / name / Path(*parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(dist.locate_file(item), target)
        # Include esptool's matching Python sources and bundled stub data.
        import esptool
        shutil.copytree(Path(esptool.__file__).parent, root / "third_party" / "esptool-source",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        python_license = Path(sys.base_prefix) / "LICENSE.txt"
        if python_license.is_file():
            shutil.copy2(python_license, root / "third_party" / "Python-LICENSE.txt")
        # Some Python distributions omit Tcl's text while retaining Tk's text.
        # This fallback is the unmodified Tcl 8.6.12 upstream license.
        shutil.copy2(ROOT / "licenses" / "Tcl-license.terms", root / "third_party" / "Tcl-license.terms")
        import tkinter as tk
        interpreter = tk.Tcl()
        tcl_path = Path(interpreter.eval("info library"))
        for folder in (tcl_path, tcl_path.parent / "tk8.6"):
            for name in ("license.terms", "LICENSE", "license.txt"):
                path = folder / name
                if path.is_file():
                    shutil.copy2(path, root / "third_party" / f"{folder.name}-{name}")
        (root / "third_party" / "VERSIONS.txt").write_text("\n".join(records) + "\n", encoding="utf-8")
        sums = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}"
                for p in sorted(root.rglob("*")) if p.is_file()]
        (root / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(root.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(root).as_posix())
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None:
            raise RuntimeError("ZIP verification failed")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    print(f"Verified portable ZIP: {archive}")
    print(f"SHA256: {digest}")


if __name__ == "__main__":
    main()

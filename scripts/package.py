"""Build a deterministic source archive from explicitly allowed source paths."""
import hashlib
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
allowed = {"automation_platform", "tests", "scripts", "assets", "architecture", "docs", "commercial", "config", "examples"}
files = sorted(p for p in root.rglob("*") if p.is_file() and
               (p.relative_to(root).parts[0] in allowed or p.parent == root and p.suffix in {".md", ".toml"}) and
               "__pycache__" not in p.parts and p.suffix != ".pyc")
out = root / "dist"
out.mkdir(exist_ok=True)
archive = out / "ai-sales-automation-kit-0.2.0-preview.zip"
manifest = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n" for p in files)
with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as package:
    entries = {p.relative_to(root).as_posix(): p.read_bytes() for p in files}
    entries["CONTENTS.sha256"] = manifest.encode()
    for name, data in sorted(entries.items()):
        info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
        info.external_attr = 0o100644 << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        package.writestr(info, data)
checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
(out / "checksums.sha256").write_text(f"{checksum}  {archive.name}\n", encoding="utf-8")
print(archive.name, checksum)

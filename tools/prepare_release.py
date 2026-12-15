"""Copy the built files into website/downloads and write version.json with sizes and SHA-256.

Run from the project folder:  python website/tools/prepare_release.py
Reads:  dist/Monocle.apk  and  dist/Monocle-windows/
Writes: website/downloads/Monocle.apk, Monocle-windows.zip, version.json
Nothing is uploaded. GitHub Releases is the better place for these big files; see website/README.md.
"""
import hashlib, json, shutil, sys, zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
out = root / "website" / "downloads"
out.mkdir(parents=True, exist_ok=True)

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

info = {}
apk_src = root / "dist" / "Monocle.apk"
if apk_src.exists():
    apk = out / "Monocle.apk"
    shutil.copy2(apk_src, apk)
    info["apk"] = {"file": apk.name, "bytes": apk.stat().st_size, "sha256": sha256(apk)}
else:
    print("dist/Monocle.apk not found", file=sys.stderr)

win_src = root / "dist" / "Monocle-windows"
if win_src.is_dir():
    z = out / "Monocle-windows.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for f in sorted(win_src.rglob("*")):
            if f.is_file():
                zf.write(f, Path("Monocle-windows") / f.relative_to(win_src))
    info["windows"] = {"file": z.name, "bytes": z.stat().st_size, "sha256": sha256(z)}
else:
    print("dist/Monocle-windows not found", file=sys.stderr)

info["version"] = "0.1.0"
(out / "version.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
print(json.dumps(info, indent=2))

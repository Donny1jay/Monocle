"""Make img/qr.svg: a code that opens the website on a phone.

Usage:  python website/tools/make_qr.py https://YOURNAME.github.io/REPO/
Needs:  pip install segno   (small, MIT licence, no other packages)
Check the finished code by scanning it with a phone before you publish.
"""
import sys
from pathlib import Path
try:
    import segno
except ImportError:
    sys.exit("Install the code maker first:  pip install segno")
if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit("Give the public address, starting with https://")
out = Path(__file__).resolve().parents[1] / "img" / "qr.svg"
segno.make(sys.argv[1], error="m").save(out, scale=8, border=2, dark="#0b0f14", light="#ffffff")
print("Wrote", out)

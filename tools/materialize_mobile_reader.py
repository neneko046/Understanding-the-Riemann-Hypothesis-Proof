"""Materialize direct reader HTML with mobile assets, without changing proof data."""
from pathlib import Path

docs = Path(__file__).resolve().parents[1] / "docs"
base = docs / "reader-base.html"
original = base.read_text(encoding="utf-8")
css = '<link rel="stylesheet" href="mobile-reader.css">'
js = '<script src="mobile-reader.js"></script>'
if original.count("</head>") != 1 or original.count("</body>") != 1:
    raise ValueError("Unexpected original reader structure")
if css in original or js in original:
    raise ValueError("Original reader already contains the mobile assets")
patched = original.replace("</head>", css + "</head>").replace("</body>", js + "</body>")
assert patched.replace(css, "").replace(js, "") == original
for name in ("index.html", "reader.html"):
    (docs / name).write_text(patched, encoding="utf-8")
print("Materialized both reader pages.")

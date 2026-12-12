"""Rebuild index.html from src/template.html by inlining the images in src/img."""
import base64, pathlib
root = pathlib.Path(__file__).parent
s = (root / "src/template.html").read_text(encoding="utf-8")
for key, name in [("__SIGN__", "sign.jpg"), ("__METALS__", "metals.jpg"), ("__STATUE__", "statue.jpg")]:
    data = base64.b64encode((root / "src/img" / name).read_bytes()).decode()
    s = s.replace(key, "data:image/jpeg;base64," + data)
for f in (root / "src/img/products").glob("*.jpg"):
    s = s.replace("__PIMG_" + f.stem + "__", "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode())
(root / "index.html").write_text(s, encoding="utf-8")
print("index.html rebuilt")

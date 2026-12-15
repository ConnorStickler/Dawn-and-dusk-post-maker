"""Build dist/index.html: inline the site fonts (and sample photos with --samples)."""
import base64, sys, pathlib
root = pathlib.Path(__file__).parent
def b64(p): return base64.b64encode((root / p).read_bytes()).decode()
faces = [
    ("Montserrat", "normal", "100 900", "fonts/montserrat.woff2"),
    ("Montserrat", "italic", "100 900", "fonts/montserrat-italic.woff2"),
    ("Quicksand", "normal", "300 700", "fonts/quicksand.woff2"),
    ("Nunito Sans", "normal", "200 1000", "fonts/nunito.woff2"),
    ("Nunito Sans", "italic", "200 1000", "fonts/nunito-italic.woff2"),
    ("Amatic SC", "normal", "400", "fonts/amatic400.woff2"),
    ("Amatic SC", "normal", "700", "fonts/amatic700.woff2"),
]
css = "".join(
    f"@font-face{{font-family:'{f}';font-style:{st};font-weight:{w};font-display:block;"
    f"src:url(data:font/woff2;base64,{b64(p)}) format('woff2')}}\n" for f, st, w, p in faces)
html = (root / "src/index.html").read_text().replace("/*FONTS*/", css)
html = html.replace("/*LOGO*/''", f"'data:image/webp;base64,{b64('assets/logo.webp')}'")
if "--samples" in sys.argv:
    imgs = ",".join(f'"data:image/jpeg;base64,{b64(f"samples/{i}.jpg")}"' for i in (1, 2, 3))
    html = html.replace("/*SAMPLES*/[]", f"[{imgs}]")
out = root / (sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "dist/index.html")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html)
print(out, len(html))

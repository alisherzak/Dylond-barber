"""
Download CDN scripts and patch Dylans Moda Barbers.html to use local copies.
Outputs: Dylans Moda Barbers-local.html (for headless Chrome screenshots)
"""
import urllib.request, os, re

BASE = r"C:\Users\alish\Documents\codex projects\DYLONS BARBER"
SRC  = os.path.join(BASE, "Dylans Moda Barbers.html")
DST  = os.path.join(BASE, "Dylans Moda Barbers-local.html")
LIB  = os.path.join(BASE, "lib")
os.makedirs(LIB, exist_ok=True)

SCRIPTS = [
    ("react.js",     "https://unpkg.com/react@18.3.1/umd/react.development.js"),
    ("react-dom.js", "https://unpkg.com/react-dom@18.3.1/umd/react-dom.development.js"),
    ("babel.js",     "https://unpkg.com/@babel/standalone@7.29.0/babel.min.js"),
]

for fname, url in SCRIPTS:
    path = os.path.join(LIB, fname)
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        print(f"  Already have {fname} ({os.path.getsize(path)//1024} KB)")
        continue
    print(f"  Downloading {fname} from {url}...")
    urllib.request.urlretrieve(url, path)
    print(f"  -> {os.path.getsize(path)//1024} KB")

# Patch the HTML: replace CDN script tags with local ones
with open(SRC, encoding="utf-8") as f:
    html = f.read()

# Replace each CDN script line
replacements = {
    'https://unpkg.com/react@18.3.1/umd/react.development.js':     'http://localhost:3000/lib/react.js',
    'https://unpkg.com/react-dom@18.3.1/umd/react-dom.development.js': 'http://localhost:3000/lib/react-dom.js',
    'https://unpkg.com/@babel/standalone@7.29.0/babel.min.js':     'http://localhost:3000/lib/babel.js',
}

for cdn, local in replacements.items():
    html = html.replace(cdn, local)

# Remove integrity / crossorigin attributes (SRI doesn't apply to same-origin but clean anyway)
html = re.sub(r'\s+integrity="sha384-[^"]*"', '', html)
html = re.sub(r'\s+crossorigin="[^"]*"', '', html)

with open(DST, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\nPatched HTML saved: {DST}")
print("Script tags now use localhost:3000/lib/...")


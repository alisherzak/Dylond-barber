"""Quick CDP debug test — try file:// URL."""
import subprocess, time, json, base64, os, sys, tempfile
import urllib.request

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 9225

# Test two URLs:
URLS = [
    ("localhost", "http://localhost:3000/Dylans%20Moda%20Barbers-local.html"),
    ("127.0.0.1", "http://127.0.0.1:3000/Dylans%20Moda%20Barbers-local.html"),
    ("file", "file:///C:/Users/alish/Documents/codex%20projects/DYLONS%20BARBER/Dylans%20Moda%20Barbers.html"),
]

def test_url(label, url, udd):
    import websocket
    print(f"\n=== {label}: {url[:60]} ===")

    # Kill any previous chrome on port
    subprocess.run(
        ["powershell", "-Command",
         f"Get-NetTCPConnection -LocalPort {PORT} -EA SilentlyContinue | % {{ Stop-Process -Id $_.OwningProcess -Force -EA SilentlyContinue }}"],
        capture_output=True, timeout=5)
    time.sleep(0.3)

    proc = subprocess.Popen([
        CHROME, "--headless=old", "--disable-gpu",
        f"--user-data-dir={udd}",
        f"--remote-debugging-port={PORT}",
        "--window-size=800,600",
        "--remote-allow-origins=*",
        "--no-first-run",
        "--allow-running-insecure-content",
        "--disable-extensions",
        "--disable-component-extensions-with-background-pages",
        "about:blank"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for i in range(30):
        try:
            with urllib.request.urlopen(f"http://localhost:{PORT}/json/list", timeout=2) as r:
                if json.loads(r.read()): break
        except: pass
        time.sleep(0.3)

    with urllib.request.urlopen(f"http://localhost:{PORT}/json/list") as r:
        tabs = json.loads(r.read())
    ws = websocket.WebSocket()
    ws.settimeout(15)
    ws.connect(tabs[0]["webSocketDebuggerUrl"])
    _id = [0]

    def send(method, params=None):
        _id[0] += 1
        cid = _id[0]
        ws.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
        deadline = time.time() + 15
        while time.time() < deadline:
            try: data = json.loads(ws.recv())
            except Exception as e: print(f"  recv({method}): {e}"); return {}
            if data.get("id") == cid: return data.get("result", {})
        print(f"  TIMEOUT: {method}"); return {}

    send("Page.enable")
    send("Runtime.enable")
    r = send("Page.navigate", {"url": url})
    print(f"  navigate result: {r}")
    time.sleep(5)

    r = send("Runtime.evaluate", {
        "expression": """JSON.stringify({
            url: location.href,
            title: document.title,
            bodyLen: document.body ? document.body.innerHTML.length : -1,
            scripts: Array.from(document.scripts).map(s=>s.src||'inline').join(' | '),
            rootKids: document.getElementById('root')?.children.length || 0,
            react: typeof React,
            babel: typeof Babel
        })""",
        "returnByValue": True
    })
    print(f"  After 5s: {r.get('result',{}).get('value','ERR')}")

    ws.close()
    proc.terminate()
    time.sleep(0.5)

try:
    import websocket
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "websocket-client", "-q"], check=True)

udd = tempfile.mkdtemp(prefix="chrome-test-")
try:
    for label, url in URLS:
        test_url(label, url, udd + f"-{label}")
finally:
    import shutil
    shutil.rmtree(udd, ignore_errors=True)


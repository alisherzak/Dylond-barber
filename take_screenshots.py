"""
Take 4 screenshots of Dylans Moda Barbers website using Chrome CDP (--headless=old + --user-data-dir).
Saves: desktop.png, mob_hero.png, mob_services.png, mob_location.png
"""
import subprocess, time, json, base64, os, sys, tempfile, shutil
import urllib.request

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
URL    = "file:///C:/Users/alish/Documents/codex%20projects/DYLONS%20BARBER/Dylans%20Moda%20Barbers.html"
OUT    = r"C:\Users\alish\Documents\codex projects\DYLONS BARBER\screenshots"
PORT   = 9224   # separate port from previous attempts

# ── helpers ────────────────────────────────────────────────────────────────

def launch_chrome(udd, width, height, mobile=False):
    """Launch headless=old Chrome with its own user-data-dir."""
    args = [
        CHROME,
        "--headless=old",
        "--disable-gpu",
        f"--user-data-dir={udd}",
        f"--remote-debugging-port={PORT}",
        f"--window-size={width},{height}",
        "--hide-scrollbars",
        "--remote-allow-origins=*",
        "--no-first-run",
        "--disable-extensions",
        "--disable-background-timer-throttling",
        "--disable-renderer-backgrounding",
        "--disable-backgrounding-occluded-windows",
        "--disable-extensions",
        "--disable-component-extensions-with-background-pages",
        "about:blank",
    ]
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Wait for debug port
    for i in range(40):
        try:
            with urllib.request.urlopen(f"http://localhost:{PORT}/json/list", timeout=2) as r:
                tabs = json.loads(r.read())
                if tabs:
                    return proc
        except Exception:
            pass
        time.sleep(0.3)
    proc.terminate()
    raise RuntimeError("Chrome debug port not ready")


class CDP:
    def __init__(self):
        try:
            import websocket as _ws
        except ImportError:
            subprocess.run([sys.executable, "-m", "pip", "install", "websocket-client", "-q"], check=True)
            import websocket as _ws

        with urllib.request.urlopen(f"http://localhost:{PORT}/json/list") as r:
            tabs = json.loads(r.read())
        ws_url = tabs[0]["webSocketDebuggerUrl"]

        import websocket as _ws2
        self.ws = _ws2.WebSocket()
        self.ws.settimeout(60)   # generous — Babel CDN can be slow
        self.ws.connect(ws_url)
        self._id = 0
        print(f"  CDP connected: {ws_url.split('/')[-1][:16]}...")

    def send(self, method, params=None):
        self._id += 1
        cid = self._id
        self.ws.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
        deadline = time.time() + 60
        while time.time() < deadline:
            try:
                raw = self.ws.recv()
            except Exception as e:
                print(f"  ws.recv error ({method}): {e}")
                return {}
            data = json.loads(raw)
            if data.get("id") == cid:
                if "error" in data:
                    print(f"  CDP err {method}: {data['error'].get('message','?')}")
                return data.get("result", {})
        print(f"  Timeout: {method}")
        return {}

    def js(self, expr):
        return self.send("Runtime.evaluate", {
            "expression": expr,
            "returnByValue": True,
            "awaitPromise": False,
        })

    def js_val(self, expr):
        return self.js(expr).get("result", {}).get("value")

    def close(self):
        try: self.ws.close()
        except: pass


def wait_for_react(cdp, max_s=45):
    """Wait until #root has children (React has rendered)."""
    print(f"  Waiting for React (up to {max_s}s)...", end="", flush=True)
    for i in range(int(max_s / 0.5)):
        count = cdp.js_val("document.getElementById('root')?.children.length || 0")
        if count and count > 0:
            print(f" mounted ({count} children, {i*0.5:.1f}s)")
            return True
        if i % 10 == 9:
            print(".", end="", flush=True)
        time.sleep(0.5)
    print(" TIMEOUT")
    return False


def capture(cdp, fname, width, height, scroll_js=None):
    path = os.path.join(OUT, fname)
    # Force ALL .reveal elements visible (IntersectionObserver won't fire in headless)
    cdp.js("""(()=>{
      if(!document.getElementById('force-reveal')){
        const s=document.createElement('style');
        s.id='force-reveal';
        s.textContent='.reveal{opacity:1!important;transform:none!important;transition:none!important;}';
        document.head.appendChild(s);
      }
      document.querySelectorAll('.reveal').forEach(el=>{
        el.style.cssText+='opacity:1!important;transform:none!important;';
        el.classList.add('visible');
      });
    })()""")
    if scroll_js:
        cdp.js(scroll_js)
        time.sleep(0.6)
        # Re-apply reveal fix after scroll (new elements may have come into DOM)
        cdp.js("document.querySelectorAll('.reveal').forEach(el=>{el.style.cssText+='opacity:1!important;transform:none!important;';el.classList.add('visible');})")
        time.sleep(0.2)
    # Hide tweaks panel (dev-only UI)
    cdp.js("const tp=document.getElementById('tweaks-panel'); if(tp)tp.style.display='none';")
    time.sleep(0.2)
    # Use scrollY so clip captures the currently-visible section, not the page top
    scroll_y = cdp.js_val("Math.round(window.scrollY||document.documentElement.scrollTop)") or 0
    print(f"    scrollY={scroll_y}")
    res = cdp.send("Page.captureScreenshot", {
        "format": "png",
        "clip": {"x": 0, "y": scroll_y, "width": width, "height": height, "scale": 1}
    })
    if "data" not in res:
        print(f"  ERROR: no screenshot data for {fname}")
        return False
    os.makedirs(OUT, exist_ok=True)
    with open(path, "wb") as f:
        f.write(base64.b64decode(res["data"]))
    print(f"  Saved {fname} ({os.path.getsize(path)//1024} KB)")
    return True


# ── main ────────────────────────────────────────────────────────────────────

def run():
    # ── DESKTOP ──────────────────────────────────────────────
    print("\n[1/4] Desktop (1280x900)...")
    udd1 = tempfile.mkdtemp(prefix="chrome-desktop-")
    try:
        proc = launch_chrome(udd1, 1280, 900)
        cdp = CDP()
        cdp.send("Page.enable")
        cdp.send("Runtime.enable")
        cdp.send("Emulation.setDeviceMetricsOverride", {
            "width": 1280, "height": 900, "deviceScaleFactor": 1, "mobile": False
        })
        print("  Navigating...")
        cdp.send("Page.navigate", {"url": URL})
        wait_for_react(cdp)
        time.sleep(1.0)  # CSS animations settle
        cdp.js("window.scrollTo(0,0); document.querySelectorAll('.mobile-bar').forEach(e=>e.style.display='none');")
        time.sleep(0.3)
        capture(cdp, "desktop.png", 1280, 900)
        cdp.close()
        proc.terminate()
    finally:
        time.sleep(0.5)
        shutil.rmtree(udd1, ignore_errors=True)

    # ── MOBILE ────────────────────────────────────────────────
    print("\n[2-4/4] Mobile (390x844)...")
    udd2 = tempfile.mkdtemp(prefix="chrome-mobile-")
    try:
        proc = launch_chrome(udd2, 390, 844)
        cdp = CDP()
        cdp.send("Page.enable")
        cdp.send("Runtime.enable")
        cdp.send("Emulation.setDeviceMetricsOverride", {
            "width": 390, "height": 844, "deviceScaleFactor": 2,
            "mobile": True, "screenWidth": 390, "screenHeight": 844
        })
        print("  Navigating...")
        cdp.send("Page.navigate", {"url": URL})
        wait_for_react(cdp)
        time.sleep(1.0)
        cdp.js("const tp=document.getElementById('tweaks-panel'); if(tp)tp.style.display='none';")

        print("  [2] mob_hero...")
        capture(cdp, "mob_hero.png", 390, 844,
                scroll_js="window.scrollTo(0,0)")

        print("  [3] mob_services...")
        capture(cdp, "mob_services.png", 390, 844,
                scroll_js="(()=>{const e=document.getElementById('services');if(e)e.scrollIntoView({behavior:'instant'})})()")

        print("  [4] mob_location...")
        capture(cdp, "mob_location.png", 390, 844,
                scroll_js="(()=>{const e=document.getElementById('location');if(e)e.scrollIntoView({behavior:'instant'})})()")

        cdp.close()
        proc.terminate()
    finally:
        time.sleep(0.5)
        shutil.rmtree(udd2, ignore_errors=True)

    # ── SUMMARY ───────────────────────────────────────────────
    print("\nResults:")
    for f in ["desktop.png", "mob_hero.png", "mob_services.png", "mob_location.png"]:
        p = os.path.join(OUT, f)
        ok = os.path.exists(p) and os.path.getsize(p) > 10000
        kb = os.path.getsize(p)//1024 if os.path.exists(p) else 0
        print(f"  {'OK' if ok else 'FAIL':4s}  {f} ({kb} KB)")

if __name__ == "__main__":
    run()


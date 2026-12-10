"""Re-sync the Content-Security-Policy in vercel.json after editing index.html.

The policy allows exactly one inline script, identified by its SHA-256 hash.
Any change to the <script> in index.html changes that hash, so run this after
every edit, before deploying:

    python3 scripts/update-csp.py
"""
import base64, hashlib, json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")
scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
assert len(scripts) == 1, "expected exactly one inline <script> in index.html"
new = "sha256-" + base64.b64encode(hashlib.sha256(scripts[0].encode()).digest()).decode()

path = root / "vercel.json"
config = json.loads(path.read_text())
for block in config["headers"]:
    for h in block["headers"]:
        if h["key"] == "Content-Security-Policy":
            h["value"] = re.sub(r"'sha256-[^']+'", "'" + new + "'", h["value"])
path.write_text(json.dumps(config, indent=2) + "\n")
print("CSP script hash:", new)

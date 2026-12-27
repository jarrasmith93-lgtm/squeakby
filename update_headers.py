"""Refresh the script and style fingerprints in _headers after editing index.html."""
import base64, hashlib, re
page = open("index.html", newline="").read()
head = open("_headers", newline="").read()
for tag in ("script", "style"):
    body = re.search(f"<{tag}>(.*?)</{tag}>", page, re.S)[1].encode()
    digest = base64.b64encode(hashlib.sha256(body).digest()).decode()
    head = re.sub(f"{tag}-src 'sha256-[^']+'", lambda m: f"{tag}-src 'sha256-{digest}'", head)
open("_headers", "w", newline="").write(head)
print("_headers updated")

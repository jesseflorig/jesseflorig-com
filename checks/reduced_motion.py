"""Allow only a reduced-motion override for the existing link transition."""
import hashlib
from pathlib import Path
import re
import sys

digest, size = sys.argv[1:]
data = Path("style.css").read_bytes()
base, change = data[:int(size)], data[int(size):]
if hashlib.sha256(base).hexdigest() != digest:
    sys.exit(1)
if not re.fullmatch(
        rb"\s*@media\s+\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)\s*"
        rb"\{\s*a\s*\{\s*transition\s*:\s*none\s*;?\s*\}\s*\}\s*", change):
    sys.exit(2)
print(hashlib.sha256(data).hexdigest())

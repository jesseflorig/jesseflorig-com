import hashlib, re, sys
data = open("style.css", "rb").read()
start = int(sys.argv[2])
if hashlib.sha256(data[:start]).hexdigest() != sys.argv[1]:
    sys.exit(1)
extra = data[start:].decode()
if (len(data) > start + 4096 or not extra.endswith("\n")
        or re.search(r'url|@import|[<>\\]|/\*', extra, re.I)):
    sys.exit(3)
required = [r"gradient\(", r"@keyframes\s", r"prefers-reduced-motion:\s*no-preference",
            r"animation\s*:", r"background"]
if any(not re.search(pattern, extra) for pattern in required) or "infinite" in extra:
    sys.exit(2)
print(hashlib.sha256(data).hexdigest())

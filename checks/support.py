"""Exercise each project verifier through its sandbox command-line interface."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def accepts(script, original, candidate, *args):
    with tempfile.TemporaryDirectory() as folder:
        target = 'style.css' if script in ('gradient', 'reduced_motion') else 'index.html'
        Path(folder, target).write_bytes(candidate)
        result = subprocess.run([sys.executable, '-I', str(Path(__file__).with_name(script + '.py')),
                                 hashlib.sha256(original).hexdigest(), str(len(original)), *args],
                                cwd=folder, capture_output=True)
        return result.returncode == 0 and result.stdout.strip() == hashlib.sha256(candidate).hexdigest().encode()

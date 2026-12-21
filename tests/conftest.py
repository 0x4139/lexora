import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

# Tests pick their browser backend explicitly: a developer's exported MORROW_* must not reroute
# the Chromium crawl tests. The Morrow integration test (test_crawl_morrow.py) reads the saved values.
MORROW_ENV = {k: os.environ.pop(k) for k in ("MORROW_URL", "MORROW_API_KEY", "MORROW_PROXY") if k in os.environ}
# No internet in tests: the crawl's exit-IP geo lookup is off unless a test turns it on.
os.environ.setdefault("LEXORA_GEOIP_URL", "off")

"""Import only the existing public artwork; never redraw, crop or re-encode."""
from io import BytesIO
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlparse
import hashlib
import tempfile
from PIL import Image

LIMIT=10*1024*1024
def verify_png(payload):
    with Image.open(BytesIO(payload)) as im:
        if im.format!="PNG" or im.width*im.height>16000000:
            raise ValueError("Expected a bounded original PNG")
        im.verify()
def import_missing(root,badges):
    for b in badges:
        source=b["source"]
        if not source.startswith("https://"):continue
        host=urlparse(source).hostname
        if host not in ("images.credly.com","github.com"):
            raise ValueError("Unexpected original badge host")
        dest=root/b["local"]
        if dest.is_file():
            verify_png(dest.read_bytes());continue
        try:
            with urlopen(Request(source,headers={"User-Agent":"Brajesh-profile-badge-import/1.0"}),timeout=15) as response:
                if urlparse(response.geturl()).scheme!="https":raise ValueError("Non-HTTPS redirect")
                payload=response.read(LIMIT+1)
            if len(payload)>LIMIT:raise ValueError("Badge exceeds size limit")
            verify_png(payload)
            dest.parent.mkdir(parents=True,exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as f:
                f.write(payload);tmp=Path(f.name)
            tmp.replace(dest)
            print(f"Imported original {b['local']} sha256={hashlib.sha256(payload).hexdigest()}")
        except Exception as exc:
            print(f"::warning::Original badge import unavailable: {b['local']} ({type(exc).__name__}); retaining source URL")

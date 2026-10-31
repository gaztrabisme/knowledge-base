#!/usr/bin/env python3
"""Run inside the S1 engine container: inspect config/status only, never generate."""
import hashlib
import json
from pathlib import Path
import urllib.request


def status(config='/opt/sandbox/engine-ab12.json'):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def get(path):
        with opener.open('http://127.0.0.1:8081' + path, timeout=10) as response:
            return json.load(response)
    settings = get('/settings')
    return dict(engine_config_sha256=hashlib.sha256(Path(config).read_bytes()).hexdigest(),
                props=get('/props'), shared_settings=settings['defaults'])


if __name__ == '__main__':
    print(json.dumps(status(), ensure_ascii=False, separators=(',', ':')))

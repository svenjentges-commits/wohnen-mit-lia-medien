#!/usr/bin/env python3
"""Listet neue Kommentare der veröffentlichten Beiträge (zur Beantwortung nach den Leitplanken)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://graph.facebook.com/v21.0/'
def get(path):
    out = subprocess.run(['curl', '-sS', '-g', '-H', 'Authorization: Bearer proxy-injected', API + path], capture_output=True, text=True).stdout
    return json.loads(out or '{}')
for e in json.load(open(os.path.join(ROOT, 'log', 'published.json'), encoding='utf-8')):
    r = get(f"{e['media_id']}/comments?fields=id,text,username,timestamp,replies{{id,text,username}}")
    if 'error' in r:
        sys.exit(f"FEHLER bei Beitrag {e['nr']}: {r['error'].get('message')} (Code {r['error'].get('code')}/{r['error'].get('error_subcode')})")
    data = r.get('data', [])
    for c in data:
        print(json.dumps({'beitrag': e['nr'], **c}, ensure_ascii=False))

#!/usr/bin/env python3
"""Veröffentlicht Beiträge aus plan/posts.json auf Instagram (@wohnenmitlia).

  python3 tools/publish.py due        # alle freigegebenen, fälligen, noch nicht veröffentlichten Beiträge
  python3 tools/publish.py 05         # einen bestimmten Beitrag (muss freigegeben sein)
  python3 tools/publish.py 05 --dry   # nur anzeigen, nichts senden

Der Token wird vom Netzwerk-Proxy für graph.facebook.com eingesetzt; im Skript steht nur ein Platzhalter.
"""
import json, os, subprocess, sys, time, datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = 'https://raw.githubusercontent.com/svenjentges-commits/wohnen-mit-lia-medien/main/'
API = 'https://graph.facebook.com/v21.0/'
PLAN = os.path.join(ROOT, 'plan', 'posts.json')
LOG = os.path.join(ROOT, 'log', 'published.json')

def api(method, path, **params):
    cmd = ['curl', '-sS', '-g', '-X', method, '-H', 'Authorization: Bearer proxy-injected', API + path]
    for k, v in params.items():
        cmd += ['--data-urlencode', f'{k}={v}'] if method == 'POST' else []
    if method == 'GET' and params:
        cmd = cmd[:-1] + [API + path + '?' + '&'.join(f'{k}={v}' for k, v in params.items())]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=120).stdout
    data = json.loads(out or '{}')
    if 'error' in data:
        raise RuntimeError(f'{path}: {data["error"].get("message")}')
    return data

def wait(cid, minutes=10):
    for _ in range(minutes * 6):
        st = api('GET', cid, fields='status_code,status')
        if st.get('status_code') == 'FINISHED':
            return
        if st.get('status_code') in ('ERROR', 'EXPIRED'):
            raise RuntimeError(f'Container {cid}: {st}')
        time.sleep(10)
    raise RuntimeError(f'Container {cid} nicht fertig nach {minutes} min')

def publish(post, ig, dry=False):
    caption = open(os.path.join(ROOT, post['caption']), encoding='utf-8').read().strip()
    urls = [RAW + f for f in post['dateien']]
    print(f"→ {post['nr']} {post['typ']} {post['titel']} ({len(urls)} Datei(en))")
    if dry:
        print('\n'.join(urls)); print(caption[:200] + '…'); return None
    if post['typ'] == 'reel':
        cid = api('POST', f'{ig}/media', media_type='REELS', video_url=urls[0], caption=caption, share_to_feed='true')['id']
        wait(cid)
    else:
        kids = []
        for u in urls:
            kids.append(api('POST', f'{ig}/media', image_url=u, is_carousel_item='true')['id'])
        for k in kids:
            wait(k, 3)
        cid = api('POST', f'{ig}/media', media_type='CAROUSEL', children=','.join(kids), caption=caption)['id']
        wait(cid, 3)
    mid = api('POST', f'{ig}/media_publish', creation_id=cid)['id']
    link = api('GET', mid, fields='permalink').get('permalink')
    print(f'  veröffentlicht: {link}')
    if post.get('kommentar') and post.get('kommentar_freigegeben'):
        try:
            api('POST', f'{mid}/comments', message=post['kommentar']); print('  Bonus-Kommentar gesetzt')
        except Exception as ex:
            print(f'  Bonus-Kommentar fehlgeschlagen: {ex}')
    return {'nr': post['nr'], 'titel': post['titel'], 'media_id': mid, 'permalink': link,
            'zeit': datetime.datetime.now(ZoneInfo('Europe/Berlin')).isoformat(timespec='minutes')}

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; dry = '--dry' in sys.argv
    plan = json.load(open(PLAN, encoding='utf-8')); log = json.load(open(LOG, encoding='utf-8'))
    done = {e['nr'] for e in log}; tz = ZoneInfo(plan['zeitzone']); now = datetime.datetime.now(tz)
    def due(p):
        t = datetime.datetime.fromisoformat(f"{p['datum']}T{p['uhrzeit']}").replace(tzinfo=tz)
        return t <= now
    if not args or args[0] == 'due':
        todo = [p for p in plan['posts'] if p['freigegeben'] and p['nr'] not in done and due(p)]
    else:
        todo = [p for p in plan['posts'] if p['nr'] in args]
        for p in todo:
            if p['nr'] in done: sys.exit(f"{p['nr']} ist schon veröffentlicht")
            if not p['freigegeben'] and not dry: sys.exit(f"{p['nr']} ist nicht freigegeben")
    if not todo:
        print('Nichts fällig.'); return
    for p in sorted(todo, key=lambda p: (p['datum'], p['uhrzeit'])):
        entry = publish(p, plan['instagram_user_id'], dry)
        if entry:
            log.append(entry); json.dump(log, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()

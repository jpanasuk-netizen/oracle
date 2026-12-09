import urllib.request, json, time, datetime, gzip, io

def fetch(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0 Safari/537.36',
        'Accept': 'application/json',
        'Accept-Encoding': 'gzip'})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
        if r.headers.get('Content-Encoding') == 'gzip':
            raw = gzip.GzipFile(fileobj=io.BytesIO(raw)).read()
        return json.loads(raw.decode('utf-8', 'replace'))

ids = {
    'gen1qodw37': '1qodw37',
    'gorv1ni58g3': '1ni58g3',
    'weld1mt0vou': '1mt0vou',
    'weld1m2hmvj': '1m2hmvj',
    'offgrid1kh3gim': '1kh3gim',
    'chick1k5733d': '1k5733d',
    'chick1jls3h7': '1jls3h7',
    'gen1ea855k': '1ea855k',
    'offgrid1l1t7du': '1l1t7du',
    'offgrid1j40atn': '1j40atn',
    'offgrid1ehk8wn': '1ehk8wn',
}
now = time.time()
for label, pid in ids.items():
    for host in ('https://old.reddit.com', 'https://www.reddit.com'):
        try:
            data = fetch('%s/comments/%s.json?limit=1&raw_json=1' % (host, pid))
            post = data[0]['data']['children'][0]['data']
            age = (now - post['created_utc']) / 86400
            print(label, datetime.datetime.utcfromtimestamp(post['created_utc']).date().isoformat(),
                  'age %.0fd' % age, 'comments', post.get('num_comments'), flush=True)
            break
        except Exception as e:
            err = type(e).__name__ + ' ' + str(e)[:60]
    else:
        print(label, 'ERR', err, flush=True)

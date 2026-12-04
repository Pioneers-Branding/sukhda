import urllib.request
import re

url = 'https://www.facebook.com/reel/1046706807865177/'
req = urllib.request.Request(url, headers={'User-Agent': 'facebookexternalhit/1.1'})
try:
    resp = urllib.request.urlopen(req, timeout=10)
    html = resp.read().decode('utf-8', 'ignore')
    print('Status:', resp.status, 'len:', len(html))
    print('title:', re.findall(r'<title>(.*?)</title>', html))
    for m in re.findall(r'<meta[^>]+property=["\']og:([^"\']+)["\'][^>]+content=["\']([^"\']+)["\']', html):
        print('og:', m[0], '->', m[1][:140])
except Exception as e:
    print('Err:', e)

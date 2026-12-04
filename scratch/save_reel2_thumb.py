import urllib.request
import re
import html as htmllib

url = 'https://www.facebook.com/reel/1046706807865177/'
req = urllib.request.Request(url, headers={'User-Agent': 'facebookexternalhit/1.1'})
page = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', 'ignore')

m = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)["\']', page)
if not m:
    raise RuntimeError("og:image not found")

img_url = htmllib.unescape(m.group(1))
print("Downloading og:image:", img_url[:100])
img_req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
img_data = urllib.request.urlopen(img_req, timeout=10).read()

with open('assets/images/csr-reel-matloda.jpg', 'wb') as fp:
    fp.write(img_data)

print("Saved assets/images/csr-reel-matloda.jpg, size:", len(img_data))

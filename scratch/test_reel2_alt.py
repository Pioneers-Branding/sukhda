import urllib.request
import urllib.parse
import re

og_url = 'https://www.facebook.com/sukhdahospital/videos/bringing-quality-healthcare-to-matloda-village-%EF%B8%8Fsukhda-multispeciality-hospital-/1046706807865177/'
for ep in ['video.php', 'post.php']:
    u = f'https://www.facebook.com/plugins/{ep}?href={urllib.parse.quote(og_url, safe="")}&show_text=false&width=360'
    body = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=10).read().decode('utf-8', 'ignore')
    clean = re.sub(r'<script.*?</script>', '', body, flags=re.S)
    texts = [t.strip() for t in re.findall(r'>([^<]{15,140})<', clean) if t.strip()]
    print(ep, 'len=', len(body), 'texts=', texts[:3])

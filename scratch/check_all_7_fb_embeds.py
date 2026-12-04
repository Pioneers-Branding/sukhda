import urllib.request
import urllib.parse
import re

reels = [
    ("https://www.facebook.com/share/r/1QfvvgvFkV/", "https://www.facebook.com/reel/1279753754234546/"),
    ("https://www.facebook.com/share/r/18qbdVW1uc/", "https://www.facebook.com/reel/1046706807865177/"),
    ("https://www.facebook.com/share/r/1ExhgSVRmy/", "https://www.facebook.com/reel/1557381542713295/"),
    ("https://www.facebook.com/share/r/18q8T39CLH/", "https://www.facebook.com/reel/4650395368527238/"),
    ("https://www.facebook.com/share/r/1F75567j1G/", "https://www.facebook.com/reel/1495571201828383/"),
    ("https://www.facebook.com/share/r/1A6wZx7o9b/", "https://www.facebook.com/reel/891271993970977/"),
    ("https://www.facebook.com/share/r/1FqnEZ7Lmv/", "https://www.facebook.com/reel/1007421078570657/"),
]

for orig, canon in reels:
    url = f"https://www.facebook.com/plugins/video.php?href={urllib.parse.quote(canon, safe='')}&show_text=false&width=320"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    resp = urllib.request.urlopen(req, timeout=10)
    body = resp.read().decode("utf-8", "ignore")
    # check if Unavailable / disabled message appears
    unavail = "video is no longer available" in body.lower() or "sorry, this content" in body.lower()
    print(f"{canon} -> HTTP {resp.status}, unavail={unavail}, bytes={len(body)}")

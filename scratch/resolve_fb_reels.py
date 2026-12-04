import urllib.request
import urllib.error
import re

urls = [
    "https://www.facebook.com/share/r/1QfvvgvFkV/",
    "https://www.facebook.com/share/r/18qbdVW1uc/",
    "https://www.facebook.com/share/r/1ExhgSVRmy/",
    "https://www.facebook.com/share/r/18q8T39CLH/",
    "https://www.facebook.com/share/r/1F75567j1G/",
    "https://www.facebook.com/share/r/1A6wZx7o9b/",
    "https://www.facebook.com/share/r/1FqnEZ7Lmv/",
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)

for u in urls:
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    try:
        resp = opener.open(req, timeout=10)
        print(u, "-> status", resp.status, "headers Location:", resp.headers.get("Location"))
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location")
        print(u, "-> HTTP", e.code, "Location:", loc)
    except Exception as ex:
        print(u, "-> ERR:", ex)

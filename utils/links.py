"""Reading web links typed in chat."""
import re
from urllib.request import Request, urlopen

# --- Link Reader Helper ---
def fetch_url_text(url: str, max_chars: int = 8000) -> str:
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=8) as resp:
            raw = resp.read().decode("utf-8", errors="ignore")
        raw = re.sub(r"<(script|style)[^>]*>[\s\S]*?</\1>", " ", raw, flags=re.IGNORECASE)
        text = re.sub(r"<[^>]+>", " ", raw)
        text = re.sub(r"\s+", " ", text).strip()
        return text[:max_chars]
    except Exception as e:
        return f"[Could not read link {url}: {e}]"

def read_links_in_text(user_text: str) -> str:
    urls = re.findall(r"https?://[^\s<>\"']+", user_text)
    if not urls:
        return ""
    blocks = []
    for u in urls[:2]:
        content = fetch_url_text(u)
        if content:
            blocks.append(f"\n\n[CONTENT FROM LINK: {u}]\n{content}")
    return "".join(blocks)

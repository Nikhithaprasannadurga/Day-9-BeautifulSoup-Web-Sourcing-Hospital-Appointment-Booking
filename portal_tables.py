import json
from pathlib import Path
from urllib.parse import urlparse
import requests
import pandas as pd
from bs4 import BeautifulSoup

class PortalScrapeError(RuntimeError):
    pass

def load_settings(path="config/settings.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def validate_public_url(url):
    if not isinstance(url,str) or not url.strip():
        raise PortalScrapeError("Target URL is required.")
    p=urlparse(url.strip())
    if p.scheme not in ("http","https") or not p.netloc:
        raise PortalScrapeError("Use a valid http:// or https:// URL.")
    if p.username or p.password:
        raise PortalScrapeError("URLs with embedded credentials are not allowed.")
    return url.strip()

def parse_html_tables(html, selector="table"):
    if not isinstance(html,str) or not html.strip():
        raise PortalScrapeError("HTML is empty.")
    soup=BeautifulSoup(html,"html.parser")
    found=soup.select(selector)
    if not found:
        raise PortalScrapeError(f"No tables found for selector: {selector}")
    frames=[]
    for table in found:
        rows=[]
        for tr in table.select("tr"):
            cells=tr.find_all(["th","td"],recursive=False)
            if cells:
                rows.append([c.get_text(" ",strip=True) for c in cells])
        if len(rows)>=2:
            headers=rows[0]
            rows=[(r+[""]*len(headers))[:len(headers)] for r in rows[1:]]
            frames.append(pd.DataFrame(rows,columns=headers))
    if not frames:
        raise PortalScrapeError("Tables found, but no table has both headings and data.")
    return frames

def fetch_public_tables(url, timeout_seconds=15, selector="table"):
    url=validate_public_url(url)
    if not isinstance(timeout_seconds,int) or not 1<=timeout_seconds<=60:
        raise PortalScrapeError("Timeout must be an integer from 1 to 60 seconds.")
    try:
        r=requests.get(url,headers={"User-Agent":"EducationalHospitalTableResearch/1.0"},timeout=timeout_seconds)
        r.raise_for_status()
    except requests.RequestException as e:
        raise PortalScrapeError(f"Public page request failed: {e}") from e
    if "html" not in r.headers.get("Content-Type","").lower():
        raise PortalScrapeError("Target did not return HTML.")
    return parse_html_tables(r.text,selector)

def main():
    s=load_settings()
    print("Fetching allowed public page:",s["target_url"])
    tables=fetch_public_tables(s["target_url"],s["timeout_seconds"],s["table_selector"])
    out=Path(s["output_directory"]); out.mkdir(parents=True,exist_ok=True)
    for i,df in enumerate(tables,1):
        path=out/f"portal_table_{i}.csv"; df.to_csv(path,index=False)
        print(f"Saved {len(df)} rows -> {path}")
    print("Extracted tables:",len(tables))

if __name__=="__main__":
    main()

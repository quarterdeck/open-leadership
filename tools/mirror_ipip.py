#!/usr/bin/env python3
# SPDX-License-Identifier: MIT. Copyright (c) Quarterdeck.
"""Copies the International Personality Item Pool website (https://ipip.ori.org/) into a folder,
byte for byte, and writes MANIFEST.csv. Usage:
   python3 tools/mirror_ipip.py archive/ipip.ori.org"""
import csv, hashlib, re, sys, time
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

HOST = "ipip.ori.org"
START = f"https://{HOST}/index.htm"
# Live pages that no link on the site reaches.
UNLINKED_PAGES = [f"https://{HOST}/newTranslations.htm"]
USER_AGENT = "open-leadership-archive/1.0 (copy of a public-domain resource)"
DELAY_SECONDS = 1.0


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src", "background") and value:
                self.links.append(value.strip())


def local_path(url):
    path = unquote(urlsplit(url).path)
    if path.endswith("/"):
        path += "index.htm"
    return path.lstrip("/")


def is_on_site(url):
    parts = urlsplit(url)
    return parts.scheme in ("http", "https") and parts.hostname == HOST


def fetch(url):
    request = Request(url.replace(" ", "%20"), headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=60) as response:
        return response.status, response.read()


def mirror(out_dir):
    queue = [START] + UNLINKED_PAGES
    seen, rows, failures = {local_path(url).lower() for url in queue}, [], []
    while queue:
        url = queue.pop(0)
        path = local_path(url)
        try:
            status, body = fetch(url)
        except (HTTPError, URLError, TimeoutError) as error:
            failures.append((url, str(error)))
            print("FAIL", url, error, file=sys.stderr)
            time.sleep(DELAY_SECONDS)
            continue
        target = out_dir / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
        rows.append([url, path, status, len(body), hashlib.sha256(body).hexdigest()])
        print(len(rows), path, len(body))
        if path.lower().endswith((".htm", ".html")):
            parser = LinkParser()
            parser.feed(body.decode("latin-1"))
            for link in parser.links:
                absolute = urljoin(url, link.split("#")[0])
                key = local_path(absolute).lower()
                if is_on_site(absolute) and key not in seen:
                    seen.add(key)
                    queue.append(absolute)
        time.sleep(DELAY_SECONDS)

    today = date.today().isoformat()
    with open(out_dir / "MANIFEST.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["url", "path", "status", "bytes", "sha256", "retrieved"])
        writer.writerows(sorted(row + [today] for row in rows))
        for url, error in failures:
            writer.writerow([url, "", "failed: " + error, "", "", today])
    print(f"{len(rows)} files, {len(failures)} failures")


if __name__ == "__main__":
    mirror(Path(sys.argv[1]))

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT. Copyright (c) Quarterdeck.
"""Copies the International Personality Item Pool website (https://ipip.ori.org/) and makes each
page into a Markdown file. Documents (PDF, Word, Excel, CSV, images) are kept with no change.
Needs pandoc. Usage:
   python3 tools/mirror_ipip.py archive/ipip.ori.org [DOWNLOAD_DIR]
With DOWNLOAD_DIR, the script keeps the downloaded files there, and uses them again if the
folder already holds a download."""
import csv, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile, time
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
FILTER = Path(__file__).with_name("ipip_to_markdown.lua")
# Word puts the parts of a page that it saves as HTML into a folder with one of these endings.
# Browsers do not need them, so the archive does not keep them.
WORD_HELPER_FOLDERS = ("_files", "_fichiers", "-dateien")
KEEP_IN_ARCHIVE = {"README.md"}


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


def is_page(path):
    return path.lower().endswith((".htm", ".html"))


def download(raw_dir):
    """Saves each file that a link on the site reaches into raw_dir, with MANIFEST.csv."""
    queue = [START] + UNLINKED_PAGES
    seen, rows = {local_path(url).lower() for url in queue}, []
    today = date.today().isoformat()
    while queue:
        url = queue.pop(0)
        path = local_path(url)
        try:
            status, body = fetch(url)
        except (HTTPError, URLError, TimeoutError) as error:
            rows.append([url, "", f"failed: {error}", "", "", today])
            print("FAIL", url, error, file=sys.stderr)
            time.sleep(DELAY_SECONDS)
            continue
        target = raw_dir / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
        rows.append([url, path, status, len(body), hashlib.sha256(body).hexdigest(), today])
        print(len(rows), path, len(body))
        if is_page(path):
            parser = LinkParser()
            parser.feed(body.decode("latin-1"))
            for link in parser.links:
                absolute = urljoin(url, link.split("#")[0])
                key = local_path(absolute).lower()
                if is_on_site(absolute) and key not in seen:
                    seen.add(key)
                    queue.append(absolute)
        time.sleep(DELAY_SECONDS)
    with open(raw_dir / "MANIFEST.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["url", "path", "status", "bytes", "sha256", "retrieved"])
        writer.writerows(rows)


def archive_name(path):
    """The name of a downloaded file in the archive, or None if the archive does not keep it."""
    if any(part.lower().endswith(WORD_HELPER_FOLDERS) for part in Path(path).parts[:-1]):
        return None
    name = path.replace(" ", "-")
    if is_page(name):
        name = "home.md" if name.lower() == "index.htm" else re.sub(r"\.html?$", ".md", name, flags=re.I)
    return name


def decode(body):
    try:
        return body.decode("utf-8")
    except UnicodeDecodeError:
        return body.decode("cp1252", errors="replace")


def page_title(text, fallback):
    match = re.search(r"(?is)<title[^>]*>(.*?)</title>", text)
    title = re.sub(r"\s+", " ", html.unescape(match.group(1))).strip() if match else ""
    return title or fallback


def to_markdown(text, names_file):
    result = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", "-L", str(FILTER)],
        input=text, capture_output=True, text=True, check=True,
        env={**os.environ, "IPIP_NAMES": str(names_file)})
    markdown = re.sub(r"(?m)^\s+$", "", result.stdout)        # lines that hold only spaces
    markdown = re.sub(r"(?m)^\\\n", "", markdown)            # lines that hold only a line break
    markdown = re.sub(r"\\\n(?=\n)", "\n", markdown)         # a line break at the end of a paragraph
    return re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"


def convert(raw_dir, out_dir):
    with open(raw_dir / "MANIFEST.csv", newline="") as handle:
        rows = list(csv.DictReader(handle))
    names = {row["path"].lower(): archive_name(row["path"]) for row in rows if row["path"]}
    names = {path: name for path, name in names.items() if name}

    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.name not in KEEP_IN_ARCHIVE:
            shutil.rmtree(old) if old.is_dir() else old.unlink()

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as names_file:
        json.dump(names, names_file)
    try:
        for row in rows:
            name = names.get(row["path"].lower())
            row["saved_as"] = name or ("" if not row["path"] else "not kept (Word helper file)")
            if not name:
                continue
            source, target = raw_dir / row["path"], out_dir / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if not is_page(row["path"]):
                shutil.copyfile(source, target)
                continue
            text = decode(source.read_bytes())
            front_matter = f"---\ntitle: {json.dumps(page_title(text, name[:-3]))}\n---\n\n"
            note = (f"> Archive copy of <{row['url'].replace(' ', '%20')}>, taken on {row['retrieved']} and made into "
                    f"Markdown. It is not under the MIT licence of Open Leadership. See [the archive README](README.md).\n\n")
            target.write_text(front_matter + note + to_markdown(text, names_file.name))
    finally:
        os.unlink(names_file.name)

    with open(out_dir / "MANIFEST.csv", "w", newline="") as handle:
        fields = ["url", "saved_as", "status", "bytes", "sha256", "retrieved"]
        writer = csv.DictWriter(handle, fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda row: row["url"]))
    kept = sum(1 for row in rows if row["path"] and names.get(row["path"].lower()))
    failed = sum(1 for row in rows if not row["path"])
    print(f"{len(rows)} addresses: {kept} kept, {failed} failed")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    if len(sys.argv) > 2:
        raw = Path(sys.argv[2])
        if not (raw / "MANIFEST.csv").exists():
            download(raw)
        convert(raw, out)
    else:
        with tempfile.TemporaryDirectory() as raw:
            download(Path(raw))
            convert(Path(raw), out)

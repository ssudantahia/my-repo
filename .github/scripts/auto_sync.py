import argparse
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

# Zona waktu WIB (UTC+7)
WIB = timezone(timedelta(hours=7))

# Pemetaan ekstensi file untuk syntax highlighting Markdown
LANG_MAP = {
    ".py": "python", ".js": "javascript", ".ts": "typescript",
    ".html": "html", ".css": "css", ".sql": "sql", ".json": "json",
    ".yml": "yaml", ".yaml": "yaml", ".sh": "bash", ".c": "c",
    ".cpp": "cpp", ".java": "java", ".go": "go", ".rs": "rust",
}

# Regex Penanda
PATTERNS = {
    "YT": re.compile(r"(<!--\s*YT_PLAYLIST:([a-zA-Z0-9_-]+)\s*-->).*?(<!--\s*END_YT_PLAYLIST\s*-->)", re.DOTALL),
    "INCLUDE": re.compile(r"(<!--\s*INCLUDE:(.+?)\s*-->).*?(<!--\s*END_INCLUDE\s*-->)", re.DOTALL),
    "INDEX": re.compile(r"(<!--\s*AUTO_INDEX:(.+?)\s*-->).*?(<!--\s*END_AUTO_INDEX\s*-->)", re.DOTALL),
    "CODE": re.compile(r"(<!--\s*CODE:(.+?)\s*-->).*?(<!--\s*END_CODE\s*-->)", re.DOTALL),
    "TOC": re.compile(r"(<!--\s*AUTO_TOC\s*-->).*?(<!--\s*END_AUTO_TOC\s*-->)", re.DOTALL),
    "PROGRESS": re.compile(r"(<!--\s*PROGRESS\s*-->).*?(<!--\s*END_PROGRESS\s*-->)", re.DOTALL),
    "STATS": re.compile(r"(<!--\s*REPO_STATS\s*-->).*?(<!--\s*END_REPO_STATS\s*-->)", re.DOTALL),
    "RSS": re.compile(r"(<!--\s*RSS:(.+?)\s*-->).*?(<!--\s*END_RSS\s*-->)", re.DOTALL),
}


def get_all_md_files():
    """Mengambil daftar semua file .md di repositori."""
    md_files = []
    for root_dir, dirs, files in os.walk("."):
        dirs[:] = sorted(d for d in dirs if d not in (".git", ".github"))
        for f in sorted(files):
            if f.endswith(".md"):
                md_files.append(os.path.normpath(os.path.join(root_dir, f)))
    return md_files


# 1. YouTube Playlist Grid
def fetch_youtube_grid(playlist_id, columns=3):
    url = f"https://www.youtube.com/feeds/videos.xml?playlist_id={playlist_id}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as res:
            xml_data = res.read()
    except Exception as e:
        return f"\n> Gagal memuat playlist `{playlist_id}`: {e}\n"

    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    videos = [
        (e.find("yt:videoId", ns).text, e.find("atom:title", ns).text)
        for e in root.findall("atom:entry", ns)
        if e.find("yt:videoId", ns) is not None and e.find("atom:title", ns) is not None
    ]
    if not videos:
        return "\n> Playlist kosong atau bersifat Private.\n"

    width = int(100 / columns)
    html = ["\n<table>"]
    for i in range(0, len(videos), columns):
        html.append("  <tr>")
        for vid_id, title in videos[i : i + columns]:
            safe_title = title.replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
            html.append(
                f'    <td align="center" width="{width}%">\n'
                f'      <a href="https://www.youtube.com/watch?v={vid_id}" target="_blank">\n'
                f'        <img src="https://img.youtube.com/vi/{vid_id}/hqdefault.jpg" alt="{safe_title}" width="100%" /><br />\n'
                f'        <sub><b>{safe_title}</b></sub>\n'
                f'      </a>\n'
                f'    </td>'
            )
        html.append("  </tr>")
    html.append("</table>\n")
    return "\n".join(html)


# 2. Include File .md Lain
def read_include_file(relative_path):
    clean_path = relative_path.strip()
    if not os.path.isfile(clean_path):
        return f"\n> File `{clean_path}` tidak ditemukan.\n"
    with open(clean_path, "r", encoding="utf-8") as f:
        return f"\n{f.read().strip()}\n"


# 3. Auto-Index Folder
def generate_folder_index(folder_path, current_filepath):
    clean_folder = folder_path.strip()
    if not os.path.isdir(clean_folder):
        return f"\n> Folder `{clean_folder}` tidak ditemukan.\n"

    current_dir = os.path.dirname(current_filepath) or "."
    lines = [""]
    for root_dir, dirs, files in os.walk(clean_folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for f in sorted(files):
            if f.endswith(".md"):
                full_path = os.path.join(root_dir, f)
                if os.path.normpath(full_path) == os.path.normpath(current_filepath):
                    continue
                rel_link = os.path.relpath(full_path, current_dir).replace("\\", "/")
                encoded_link = urllib.parse.quote(rel_link, safe="/")
                label = os.path.splitext(f)[0].replace("_", " ").replace("-", " ")
                lines.append(f"- [{label}]({encoded_link})")

    if len(lines) == 1:
        return "\n> Belum ada file `.md` di folder ini.\n"
    return "\n".join(lines) + "\n"


# 4. Embed Kode Program
def embed_code_file(relative_path):
    clean_path = relative_path.strip()
    if not os.path.isfile(clean_path):
        return f"\n> File kode `{clean_path}` tidak ditemukan.\n"
    ext = os.path.splitext(clean_path)[1].lower()
    lang = LANG_MAP.get(ext, "")
    with open(clean_path, "r", encoding="utf-8") as f:
        code = f.read().rstrip()
    return f"\n```{lang}\n{code}\n```\n"


# 5. Auto Table of Contents (TOC)
def generate_toc(content):
    # Abaikan heading di dalam blok kode
    clean_content = re.sub(r"```.*?```", "", content, flags=re.DOTALL)
    headings = re.findall(r"^(#{2,4})\s+(.+)$", clean_content, flags=re.MULTILINE)
    if not headings:
        return "\n> Tidak ada heading untuk dibuat daftar isi.\n"

    toc_lines = [""]
    for hashes, title in headings:
        level = len(hashes) - 2
        clean_title = title.strip()
        slug = re.sub(r"[^\w\s-]", "", clean_title.lower()).strip()
        slug = re.sub(r"[\s]+", "-", slug)
        indent = "  " * level
        toc_lines.append(f"{indent}- [{clean_title}](#{slug})")
    return "\n".join(toc_lines) + "\n"


# 6. Progress Bar Checklist
def generate_progress_bar(content):
    done = len(re.findall(r"^\s*[-*]\s+\[[xX]\]", content, flags=re.MULTILINE))
    todo = len(re.findall(r"^\s*[-*]\s+\[\s\]", content, flags=re.MULTILINE))
    total = done + todo
    if total == 0:
        return "\n`░░░░░░░░░░ 0% (0/0)`\n"
    pct = int((done / total) * 100)
    filled = int(pct / 10)
    bar = "█" * filled + "░" * (10 - filled)
    return f"\n`{bar} {pct}% ({done}/{total} selesai)`\n"


# 7. Statistik Repositori
def compute_repo_stats(md_files):
    total_words = 0
    for fp in md_files:
        with open(fp, "r", encoding="utf-8") as f:
            total_words += len(f.read().split())
    now_wib = datetime.now(WIB).strftime("%d %b %Y, %H:%M WIB")
    return (
        f"\n| Metrik | Jumlah |\n"
        f"|---|---|\n"
        f"| Total Dokumen Markdown | **{len(md_files)} file** |\n"
        f"| Total Kata | **{total_words:,} kata** |\n"
        f"| Terakhir Diperbarui | **{now_wib}** |\n"
    )


# 8. Embed RSS / Blog Feed
def fetch_rss_feed(feed_url, limit=5):
    url = feed_url.strip()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as res:
            xml_data = res.read()
    except Exception as e:
        return f"\n> Gagal memuat RSS `{url}`: {e}\n"

    root = ET.fromstring(xml_data)
    items = []

    # Format RSS 2.0
    for item in root.findall(".//item")[:limit]:
        title = item.findtext("title", "Tanpa Judul").strip()
        link = item.findtext("link", "#").strip()
        items.append(f"- [{title}]({link})")

    # Format Atom (jika RSS 2.0 kosong)
    if not items:
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns)[:limit]:
            title = entry.findtext("atom:title", "Tanpa Judul", ns).strip()
            link_el = entry.find("atom:link", ns)
            link = link_el.attrib.get("href", "#") if link_el is not None else "#"
            items.append(f"- [{title}]({link})")

    return "\n" + ("\n".join(items) if items else "> Tidak ada artikel ditemukan.") + "\n"


# 9. Broken Link Checker
def check_broken_links(md_files):
    broken = []
    checked_urls = {}

    for fp in md_files:
        with open(fp, "r", encoding="utf-8") as f:
            content = re.sub(r"```.*?```", "", f.read(), flags=re.DOTALL)

        links = re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", content)
        for link in links:
            if link.startswith("#") or link.startswith("mailto:"):
                continue

            if link.startswith("http://") or link.startswith("https://"):
                if link not in checked_urls:
                    try:
                        req = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"}, method="HEAD")
                        with urllib.request.urlopen(req, timeout=8) as res:
                            checked_urls[link] = res.status < 400
                    except Exception:
                        checked_urls[link] = False
                if not checked_urls[link]:
                    broken.append((fp, link, "URL eksternal tidak dapat diakses"))
            else:
                # Link internal
                target = urllib.parse.unquote(link.split("#")[0])
                resolved = os.path.normpath(os.path.join(os.path.dirname(fp), target))
                if not os.path.exists(resolved):
                    broken.append((fp, link, "File lokal tidak ditemukan"))

    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    report = ["### Laporan Broken Link Checker\n"]
    if not broken:
        report.append("Semua link internal dan eksternal valid.")
    else:
        report.append("| File | Link Bermasalah | Keterangan |")
        report.append("|---|---|---|")
        for fp, link, reason in broken:
            report.append(f"| `{fp}` | `{link}` | {reason} |")

    report_text = "\n".join(report) + "\n"
    print(report_text)
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as sf:
            sf.write(report_text)


def process_all(run_link_check=False):
    md_files = get_all_md_files()
    repo_stats_md = compute_repo_stats(md_files)

    for fp in md_files:
        with open(fp, "r", encoding="utf-8") as f:
            original = f.read()

        updated = original
        updated = PATTERNS["YT"].sub(lambda m: f"{m.group(1)}{fetch_youtube_grid(m.group(2))}{m.group(3)}", updated)
        updated = PATTERNS["INCLUDE"].sub(lambda m: f"{m.group(1)}{read_include_file(m.group(2))}{m.group(3)}", updated)
        updated = PATTERNS["INDEX"].sub(lambda m: f"{m.group(1)}{generate_folder_index(m.group(2), fp)}{m.group(3)}", updated)
        updated = PATTERNS["CODE"].sub(lambda m: f"{m.group(1)}{embed_code_file(m.group(2))}{m.group(3)}", updated)
        updated = PATTERNS["RSS"].sub(lambda m: f"{m.group(1)}{fetch_rss_feed(m.group(2))}{m.group(3)}", updated)
        updated = PATTERNS["STATS"].sub(lambda m: f"{m.group(1)}{repo_stats_md}{m.group(2)}", updated)
        # TOC & Progress dijalankan terakhir agar menghitung isi terbaru
        updated = PATTERNS["PROGRESS"].sub(lambda m: f"{m.group(1)}{generate_progress_bar(updated)}{m.group(2)}", updated)
        updated = PATTERNS["TOC"].sub(lambda m: f"{m.group(1)}{generate_toc(updated)}{m.group(2)}", updated)

        if updated != original:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(updated)
            print(f"Updated: {fp}")

    if run_link_check:
        check_broken_links(md_files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-links", action="store_true", help="Jalankan pengecekan link rusak")
    args = parser.parse_args()
    process_all(run_link_check=args.check_links)

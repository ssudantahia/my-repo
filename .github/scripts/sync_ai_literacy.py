from __future__ import annotations

import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Konfigurasi jalur (relatif terhadap root repositori my-repo)
ROOT_DIR = Path(__file__).resolve().parents[2]
PROJECT_REL = Path("proyek/Ai-literacy-and-Inovation")
PROJECT_DIR = ROOT_DIR / PROJECT_REL
README_PATH = PROJECT_DIR / "README.md"

REPO_SLUG = os.environ.get("GITHUB_REPOSITORY", "ssudantahia/my-repo")
BRANCH_NAME = os.environ.get("GITHUB_REF_NAME", "main")
WIB = timezone(timedelta(hours=7))

# Konfigurasi modular bagian artikel & bobot progres
# Ubah nilai 'selesai' saat ada pembaruan pasca-UTS menuju 100%
ARTICLE_SECTIONS = [
    {
        "kode": "00",
        "label": "Identitas & Abstrak (Sementara)",
        "rel_path": "00-identitas-dan-abstrak/00_identitas_dan_abstrak.md",
        "bobot": 5,
        "selesai": 5,
        "target": "Johan Sudanta Hia (Aktif UTS)",
    },
    {
        "kode": "01",
        "label": "1. Pendahuluan",
        "rel_path": "01-pendahuluan/01_pendahuluan.md",
        "bobot": 25,
        "selesai": 25,
        "target": "Johan Sudanta Hia (Aktif UTS)",
    },
    {
        "kode": "02",
        "label": "2. Metode",
        "rel_path": "02-metode/02_metode.md",
        "bobot": 15,
        "selesai": 10,
        "target": "Inisiasi: Johan | Sisa 5%: Achmad B.",
    },
    {
        "kode": "03",
        "label": "3. Hasil dan Pembahasan",
        "rel_path": "03-hasil-dan-pembahasan/03_hasil_dan_pembahasan.md",
        "bobot": 30,
        "selesai": 15,
        "target": "Fondasi: Johan | Sisa 15%: Achmad B. & Winarto",
    },
    {
        "kode": "04",
        "label": "4. Tantangan, Etika, & Regulasi",
        "rel_path": "04-tantangan-dan-etika/04_tantangan_dan_etika.md",
        "bobot": 15,
        "selesai": 5,
        "target": "Pemetaan: Johan | Sisa 10%: Winarto",
    },
    {
        "kode": "05",
        "label": "5. Kesimpulan & Rekomendasi",
        "rel_path": "05-kesimpulan/05_kesimpulan.md",
        "bobot": 10,
        "selesai": 0,
        "target": "Pending (Sisa 10%: Winarto & Tim)",
    },
    {
        "kode": "06",
        "label": "Daftar Pustaka (Sementara — APA 7)",
        "rel_path": "06-daftar-pustaka/06_daftar_pustaka.md",
        "bobot": 0,  # Bagian pendukung; terbuka mengikuti penambahan materi
        "selesai": 0,
        "target": "Terbuka (Modul Sesi 1–7 + Pasca-UTS)",
    },
]

FOOTER_SECTION = {
    "kode": "07",
    "label": "Deklarasi Penggunaan AI (Footer)",
    "rel_path": "07-deklarasi-ai/07_deklarasi_penggunaan_ai.md",
    "bobot": 0,
    "selesai": 0,
    "target": "Johan Sudanta Hia (Verifikasi v0.6)",
}


def build_progress_bar(percent: int, width: int = 10) -> str:
    filled = round((percent / 100) * width)
    return "█" * filled + "░" * (width - filled)


def count_words(text: str) -> int:
    return len([w for w in text.split() if any(ch.isalnum() for ch in w)])


def get_git_audit(file_path: Path) -> tuple[str, str, str]:
    rel_from_root = file_path.relative_to(ROOT_DIR).as_posix()
    try:
        res = subprocess.run(
            ["git", "log", "-1", "--format=%an|%h|%cI", "--", rel_from_root],
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=True,
        )
        raw = res.stdout.strip()
        if not raw:
            return ("Belum di-commit", "-", "-")
        author, commit_hash, iso_time = raw.split("|", 2)
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        dt_wib = dt.astimezone(WIB).strftime("%d %b %Y, %H:%M WIB")
        return (author, commit_hash, dt_wib)
    except Exception:
        return ("Tidak tersedia", "-", "-")


def replace_block(content: str, start_marker: str, end_marker: str, new_body: str) -> str:
    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise ValueError(f"Penanda '{start_marker}' / '{end_marker}' tidak ditemukan di README.md")
    before = content[: start_idx + len(start_marker)]
    after = content[end_idx:]
    return f"{before}\n{new_body.strip()}\n{after}"


def build_banner(total_done: int, total_weight: int) -> str:
    percent = round((total_done / total_weight) * 100) if total_weight else 0
    sisa = 100 - percent
    version = f"v{percent / 100:.1f}" if percent < 100 else "v1.0 (Final)"
    bar = build_progress_bar(percent)

    if percent < 100:
        status_badge = "Work%20in%20Progress%20(UTS)-orange"
        callout = (
            "> [!WARNING]\n"
            f"> **DOKUMEN AKADEMIK BERKELANJUTAN (*WORK IN PROGRESS*) — PROGRES SAAT INI: {percent}% / 100% (TAHAP UTS)**\n"
            ">\n"
            f"> Artikel ini **belum selesai 100%**. Versi `{version} ({percent}%)` merupakan fondasi tahap UTS berbasis Modul Sesi 1–7 "
            f"dan disiapkan secara berkelanjutan untuk melengkapi **{sisa}% sisa bobot** (pendalaman studi kasus, materi perkuliahan lanjutan pasca-UTS, serta kontribusi anggota kelompok lainnya).\n"
            ">\n"
            f"> **Indikator Progres Global:** `{bar} {percent}% / 100%`"
        )
    else:
        status_badge = "Selesai%20100%25-brightgreen"
        callout = (
            "> [!TIP]\n"
            f"> **DOKUMEN AKADEMIK FINAL — PROGRES: 100% / 100%**\n"
            ">\n"
            f"> **Indikator Progres Global:** `{bar} 100% / 100%`"
        )

    return (
        f"![Status](https://img.shields.io/badge/Status-{status_badge}?style=for-the-badge)\n"
        f"![Progres](https://img.shields.io/badge/Progres%20Artikel-{percent}%25%20%2F%20100%25-blue?style=for-the-badge)\n"
        f"![Versi](https://img.shields.io/badge/Versi-{version.replace(' ', '%20')}-informational?style=for-the-badge)\n"
        f"![Sinkronisasi](https://img.shields.io/badge/Live%20Sync-GitHub%20Actions%20Bot-2ea44f?style=for-the-badge)\n\n"
        f"{callout}"
    )


def build_audit_section(all_items: list[dict], total_done: int, total_weight: int) -> str:
    now_wib = datetime.now(WIB).strftime("%d %b %Y, %H:%M WIB")
    percent = round((total_done / total_weight) * 100) if total_weight else 0
    total_words = 0

    rows = []
    checklist_lines = []

    for item in all_items:
        file_path = PROJECT_DIR / item["rel_path"]
        exists = file_path.is_file()
        text = file_path.read_text(encoding="utf-8") if exists else ""
        words = count_words(text) if exists else 0
        if item["kode"] != "07":
            total_words += words

        author, commit_hash, last_updated = get_git_audit(file_path) if exists else ("File tidak ditemukan", "-", "-")
        folder_name = Path(item["rel_path"]).parent.as_posix()
        commit_url = f"https://github.com/{REPO_SLUG}/commits/{BRANCH_NAME}/{PROJECT_REL.as_posix()}/{folder_name}"

        if item["bobot"] > 0:
            progres_col = f"**{item['selesai']}%** / {item['bobot']}%"
            done_flag = "x" if item["selesai"] >= item["bobot"] else " "
            sisa_part = item["bobot"] - item["selesai"]
            status_note = (
                f"Bobot terpenuhi ({item['selesai']}%/{item['bobot']}%)"
                if sisa_part == 0
                else f"Berjalan ({item['selesai']}%/{item['bobot']}% — tersisa {sisa_part}%)"
            )
            checklist_lines.append(f"- [{done_flag}] **{item['label']}** — {status_note} | *{item['target']}*")
        else:
            progres_col = "Pendukung"

        commit_cell = f"[`{commit_hash}`]({commit_url}) ({last_updated})" if commit_hash != "-" else f"[Lihat Log]({commit_url})"
        rows.append(
            f"| [{item['label']}](./{item['rel_path']}) | {progres_col} | {words:,} kata | `{author}` | {commit_cell} |"
        )

    table = (
        "| Bagian & Berkas Sumber | Bobot Progres | Volume | Kontributor Terakhir (Git) | Riwayat Commit (Audit) |\n"
        "| :--- | :---: | :---: | :---: | :--- |\n"
        + "\n".join(rows)
    )

    checklist = "\n".join(checklist_lines)
    summary_line = (
        f"**Ringkasan Live:** Progres Terverifikasi **{percent}% / 100%** · "
        f"Total Volume Naskah: **{total_words:,} kata** · "
        f"Sinkronisasi Bot Terakhir: **{now_wib}**"
    )

    return f"{summary_line}\n\n{table}\n\n### Checklist Penyelesaian Bab (Menuju 100%)\n\n{checklist}"


def build_live_article(sections: list[dict]) -> str:
    blocks = []
    for item in sections:
        file_path = PROJECT_DIR / item["rel_path"]
        folder_name = Path(item["rel_path"]).parent.as_posix()
        commit_url = f"https://github.com/{REPO_SLUG}/commits/{BRANCH_NAME}/{PROJECT_REL.as_posix()}/{folder_name}"

        header_meta = (
            f"<sub>Sumber berkas: [`{item['rel_path']}`](./{item['rel_path']}) · "
            f"[Audit Riwayat Commit Bagian {item['kode']}]({commit_url})</sub>\n\n"
        )

        if file_path.is_file():
            content = file_path.read_text(encoding="utf-8").strip()
            block = header_meta + content
            if item["kode"] == "06":
                block += (
                    "\n\n> [!NOTE]\n"
                    "> **Catatan Status Daftar Pustaka (`v0.6`):** Daftar rujukan di atas baru mencakup sumber Tahap UTS "
                    "(Modul Sesi 1–7 & triangulasi rujukan inti) dan masih terbuka untuk penambahan referensi dari 40% materi perkuliahan lanjutan."
                )
        else:
            block = (
                header_meta
                + f"> [!CAUTION]\n> Berkas `{item['rel_path']}` belum ditemukan di repositori."
            )

        blocks.append(block)

    return "\n\n---\n\n".join(blocks)


def build_footer(footer_item: dict) -> str:
    file_path = PROJECT_DIR / footer_item["rel_path"]
    folder_name = Path(footer_item["rel_path"]).parent.as_posix()
    commit_url = f"https://github.com/{REPO_SLUG}/commits/{BRANCH_NAME}/{PROJECT_REL.as_posix()}/{folder_name}"
    header_meta = (
        f"<sub>Sumber berkas: [`{footer_item['rel_path']}`](./{footer_item['rel_path']}) · "
        f"[Audit Riwayat Commit Deklarasi AI]({commit_url})</sub>\n\n"
    )
    if file_path.is_file():
        return header_meta + file_path.read_text(encoding="utf-8").strip()
    return header_meta + f"> Berkas `{footer_item['rel_path']}` belum ditemukan."


def main() -> None:
    if not README_PATH.is_file():
        raise FileNotFoundError(f"Template README tidak ditemukan di: {README_PATH}")

    total_weight = sum(s["bobot"] for s in ARTICLE_SECTIONS)
    total_done = sum(s["selesai"] for s in ARTICLE_SECTIONS)

    readme = README_PATH.read_text(encoding="utf-8")
    readme = replace_block(
        readme,
        "<!-- START:LIVE_BANNER -->",
        "<!-- END:LIVE_BANNER -->",
        build_banner(total_done, total_weight),
    )
    readme = replace_block(
        readme,
        "<!-- START:LIVE_AUDIT -->",
        "<!-- END:LIVE_AUDIT -->",
        build_audit_section(ARTICLE_SECTIONS + [FOOTER_SECTION], total_done, total_weight),
    )
    readme = replace_block(
        readme,
        "<!-- START:LIVE_ARTIKEL -->",
        "<!-- END:LIVE_ARTIKEL -->",
        build_live_article(ARTICLE_SECTIONS),
    )
    readme = replace_block(
        readme,
        "<!-- START:LIVE_FOOTER -->",
        "<!-- END:LIVE_FOOTER -->",
        build_footer(FOOTER_SECTION),
    )

    README_PATH.write_text(readme.rstrip() + "\n", encoding="utf-8")
    print(f"Sinkronisasi selesai: {README_PATH} (Progres {total_done}%/{total_weight}%)")


if __name__ == "__main__":
    main()

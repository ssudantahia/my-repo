Aturan dasarnya sama untuk semua penanda: **tempelkan tag pembuka dan tag penutupnya secara berpasangan** di dalam file `.md`. Biarkan bagian tengahnya kosong—bot akan otomatis mengisi dan memperbarui isi di antara kedua tag tersebut.

> **Penting:** Jangan menulis catatan manual di antara tag pembuka dan penutup, karena isinya akan selalu ditimpa oleh bot saat sinkronisasi berjalan.

---

### 1. Playlist YouTube (Kisi-kisi Thumbnail)

Menampilkan maksimal 15 video terbaru dari playlist YouTube dalam bentuk grid thumbnail yang bisa diklik.

* **Penanda:**
```markdown
<!-- YT_PLAYLIST:ID_PLAYLIST -->
> Gagal memuat playlist `ID_PLAYLIST`: HTTP Error 404: Not Found
<!-- END_YT_PLAYLIST -->

```


* **Cara pakai:** Ambil ID playlist dari URL YouTube (teks setelah `list=`). Misalnya dari `[https://www.youtube.com/playlist?list=PL12345abcde](https://www.youtube.com/playlist?list=PL12345abcde)`, tempelkan:
```markdown
## Video Pembelajaran
<!-- YT_PLAYLIST:PL12345abcde -->
> Gagal memuat playlist `PL12345abcde`: HTTP Error 404: Not Found
<!-- END_YT_PLAYLIST -->

```



---

### 2. Include File `.md` Lain (Auto-Sync)

Menyalin isi file `.md` lain ke dalam file saat ini. Jika file sumber diubah dan di-*commit*, semua file yang memanggilnya ikut terbarui.

* **Penanda:**
```markdown
<!-- INCLUDE:path/dari/root/file.md -->
> File `path/dari/root/file.md` tidak ditemukan.
<!-- END_INCLUDE -->

```


* **Cara pakai:** Tulis path lengkap dimulai dari folder terluar (root) repositori. Mendukung nama folder yang memakai spasi.
```markdown
## Ringkasan Proyek
<!-- INCLUDE:Data_Portofolio/file.md -->
> File `Data_Portofolio/file.md` tidak ditemukan.
<!-- END_INCLUDE -->

```



---

### 3. Auto-Index Folder

Membuat daftar tautan (link) otomatis ke semua file `.md` yang ada di dalam sebuah folder beserta subfoldernya.

* **Penanda:**
```markdown
<!-- AUTO_INDEX:path/folder -->
> Folder `path/folder` tidak ditemukan.
<!-- END_AUTO_INDEX -->

```


* **Cara pakai:** Tulis path folder dari root repositori. Sangat cocok ditaruh di `README.md` utama atau halaman indeks semester.
```markdown
## Daftar Materi Semester 1
<!-- AUTO_INDEX:Universitas Siber Asia/Informatika/semester_1 -->
- [Buku Algoritma dan Pemrograman](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Algoritma_dan_Pemrograman.md)
- [Buku Aljabar Linear](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Aljabar_Linear.md)
- [Buku Arsitektur dan Organisasi Komputer](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Arsitektur_dan_Organisasi_Komputer.md)
- [Buku Bahasa Inggris](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Bahasa_Inggris.md)
- [Buku Dasar Pemrograman](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Dasar_Pemrograman.md)
- [Buku Literasi Ai dan informasi](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Literasi_Ai_dan_informasi.md)
- [Buku Matematika Diskrit](Universitas%20Siber%20Asia/Informatika/semester_1/Buku-Matematika_Diskrit.md)
- [Pengenalan](Universitas%20Siber%20Asia/Informatika/semester_1/Arsitektur_dan_Pemrograman/Pengenalan.md)
- [README](Universitas%20Siber%20Asia/Informatika/semester_1/Arsitektur_dan_Pemrograman/README.md)
- [README](Universitas%20Siber%20Asia/Informatika/semester_1/Arsitektur_dan_Pemrograman/UTS_1/README.md)
<!-- END_AUTO_INDEX -->

```



---

### 4. Embed Kode Program

Menampilkan isi file kode (`.py`, `.js`, `.sql`, `.c`, `.html`, dll.) langsung ke dalam blok kode Markdown lengkap dengan *syntax highlighting*.

* **Penanda:**
```markdown
<!-- CODE:path/file_kode.ext -->
> File kode `path/file_kode.ext` tidak ditemukan.
<!-- END_CODE -->

```


* **Cara pakai:** Tulis path file kode dari root repositori.
```markdown
### Contoh Implementasi Python
<!-- CODE:Data_Portofolio/analisis.py -->
> File kode `Data_Portofolio/analisis.py` tidak ditemukan.
<!-- END_CODE -->

```



---

### 5. Daftar Isi Otomatis (*Table of Contents*)

Membaca seluruh heading (`##`, `###`, `####`) di dalam file `.md` yang sama, lalu membuat daftar isi yang bisa diklik.

* **Penanda:**
```markdown
<!-- AUTO_TOC -->
  - [1. Playlist YouTube (Kisi-kisi Thumbnail)](#1-playlist-youtube-kisi-kisi-thumbnail)
  - [2. Include File `.md` Lain (Auto-Sync)](#2-include-file-md-lain-auto-sync)
  - [3. Auto-Index Folder](#3-auto-index-folder)
  - [4. Embed Kode Program](#4-embed-kode-program)
  - [5. Daftar Isi Otomatis (*Table of Contents*)](#5-daftar-isi-otomatis-table-of-contents)
  - [6. Progress Bar Checklist](#6-progress-bar-checklist)
  - [7. Statistik Repositori](#7-statistik-repositori)
  - [8. Embed RSS / Blog Feed](#8-embed-rss-blog-feed)
  - [9. Broken Link Checker](#9-broken-link-checker)
<!-- END_AUTO_TOC -->

```


* **Cara pakai:** Tempelkan di bagian paling atas file `.md` (biasanya tepat di bawah judul `#`).
```markdown
# Catatan Matematika Diskrit

<!-- AUTO_TOC -->
  - [1. Playlist YouTube (Kisi-kisi Thumbnail)](#1-playlist-youtube-kisi-kisi-thumbnail)
  - [2. Include File `.md` Lain (Auto-Sync)](#2-include-file-md-lain-auto-sync)
  - [3. Auto-Index Folder](#3-auto-index-folder)
  - [4. Embed Kode Program](#4-embed-kode-program)
  - [5. Daftar Isi Otomatis (*Table of Contents*)](#5-daftar-isi-otomatis-table-of-contents)
  - [6. Progress Bar Checklist](#6-progress-bar-checklist)
  - [7. Statistik Repositori](#7-statistik-repositori)
  - [8. Embed RSS / Blog Feed](#8-embed-rss-blog-feed)
  - [9. Broken Link Checker](#9-broken-link-checker)
<!-- END_AUTO_TOC -->

## Logika Proposisi
...

```



---

### 6. Progress Bar Checklist

Menghitung otomatis jumlah kotak centang selesai (`- [x]`) dibanding yang belum (`- [ ]`) di dalam file yang sama, lalu menampilkannya sebagai bar progres.

* **Penanda:**
```markdown
<!-- PROGRESS -->
`██████░░░░ 66% (2/3 selesai)`
<!-- END_PROGRESS -->

```


* **Cara pakai:** Tempelkan di atas daftar tugas/checklist Anda.
```markdown
## Progres Tugas Semester 1
<!-- PROGRESS -->
`██████░░░░ 66% (2/3 selesai)`
<!-- END_PROGRESS -->

- [x] Tugas 1 Dasar Pemrograman
- [x] Kuis Matematika Diskrit
- [ ] Proyek Akhir

```



---

### 7. Statistik Repositori

Menampilkan tabel berisi total file `.md`, total kata di seluruh repositori, dan waktu pembaruan terakhir (WIB).

* **Penanda:**
```markdown
<!-- REPO_STATS -->
| Metrik | Jumlah |
|---|---|
| Total Dokumen Markdown | **23 file** |
| Total Kata | **11,825 kata** |
| Terakhir Diperbarui | **26 Dec 2026, 01:14 WIB** |
<!-- END_REPO_STATS -->

```


* **Cara pakai:** Tempelkan di `README.md` utama atau halaman profil repositori.
```markdown
## Statistik Repositori
<!-- REPO_STATS -->
| Metrik | Jumlah |
|---|---|
| Total Dokumen Markdown | **23 file** |
| Total Kata | **11,825 kata** |
| Terakhir Diperbarui | **26 Dec 2026, 01:14 WIB** |
<!-- END_REPO_STATS -->

```



---

### 8. Embed RSS / Blog Feed

Menarik 5 artikel terbaru dari blog (Medium, Dev.to, Substack, WordPress, dll.) yang menyediakan RSS/Atom feed.

* **Penanda:**
```markdown
<!-- RSS:URL_FEED -->
> Gagal memuat RSS `URL_FEED`: unknown url type: 'URL_FEED'
<!-- END_RSS -->

```


* **Cara pakai:** Tempelkan URL RSS feed yang valid.
```markdown
## Tulisan Terbaru
<!-- RSS:https://medium.com/feed/@username -->
> Gagal memuat RSS `https://medium.com/feed/@username`: HTTP Error 404: Not Found
<!-- END_RSS -->

```



---

### 9. Broken Link Checker

* **Penanda:** **Tidak perlu penanda khusus.**
* **Cara pakai:** Fitur ini otomatis memindai semua link `[teks](url)` di seluruh file `.md` setiap kali Anda melakukan `push` ke branch `main` atau menjalankan workflow secara manual.
* **Cara melihat hasil:** Buka tab **Actions** di GitHub → klik eksekusi workflow terbaru → lihat tabel **Laporan Broken Link Checker** di bagian bawah halaman (*Summary*).

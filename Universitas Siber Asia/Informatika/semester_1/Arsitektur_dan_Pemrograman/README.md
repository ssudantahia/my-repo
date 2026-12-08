<!-- INCLUDE:Universitas Siber Asia/Informatika/semester_1/Arsitektur_dan_Pemrograman/Pengenalan.md -->
# Bahasa C++
Kenapa C++ karena lebih dekat dengan bahasa mesin

1. Gunakan Bahasa C++
2. Struktur Bahasa C++

**Konsepnya**

> Program adalah deretan intruksi yang digunakan untuk mengendalikan komputer, sehingga komputer bertindak sesuai dengan yang di kehendaki oleh pembuatnya
> Program yang baik hanya jika Algoritmanya jelas dan terstruktur serta mudah di baca atau di pahami

**Algoritma** adalah langkah-langkah untuk menyelesaikannya
**Terstruktur** yang dimaksud adalah metode mengorganisasikan kode dan intruksi program supaya mudah di mengerti dan mudah di uji tes dan mudah di modifikasi

**Tahapam Membuat Program**

> 1. Defenisi Masalah <br>
> 2. Analisi Kebutuhan <br>
> 3. Pembuatan Algoritma atau Desain Algoritma <br>
> 4. Pemrograman <br>
> 5. Pengujian Pemrograman <br>
> 6. Dokumentasi <br>
> 7. Pemeliharaan

***Implementasi*** Versi (Akademik + Industri + AI)

1. **Definisi Masalah:** Kerjakan mandiri sebelum membuka editor kode atau AI.
**Inti Akademik:** Merumuskan masalah utama, batasan masukan (*input*), dan keluaran (*output*) yang diharapkan.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Discovery & Validasi Masalah:** Pastikan masalah menjawab kebutuhan nyata pengguna atau proses bisnis, bukan sekadar asumsi teknis.
* **Pemetaan Batasan & Kasus Ekstrem:** Catat sejak awal kondisi gagal yang mungkin terjadi (data kosong, format rusak, lonjakan trafik, atau akses tidak sah).
* **Penetapan Kriteria Keberhasilan:** Tentukan ukuran terukur agar tim tahu kapan solusi dianggap selesai.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Problem Framing Presisi:** Merumuskan konteks dan batasan domain secara eksplisit karena agen AI cenderung menghasilkan solusi keliru jika niat awal (*intent*) ambigu.
* **Identifikasi Risiko & Dampak Sistem:** Menetapkan batasan etika, privasi data, dan batas toleransi kesalahan sebelum desain dimulai.


* **Gerbang Minim Error:** Tulis *Problem Statement* 1 paragraf dan minimal 3 skenario gagal (*edge cases*). Jika masalah masih bisa ditafsirkan ganda, jangan lanjut ke tahap berikutnya.


2. **Analisis Kebutuhan:** Prasyarat: masalah inti dan kasus ekstrem sudah tertulis.
**Inti Akademik:** Memilah kebutuhan fungsional (apa yang dilakukan program) dan non-fungsional (performa, keamanan, keandalan).

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Spesifikasi Produk & User Story:** Memecah fitur besar menjadi skenario penggunaan kecil yang bisa diuji satu per satu.
* **Kontrak Data & API:** Menentukan struktur tipe data, format respons, dan aturan validasi antar-komponen sebelum pengodean.
* **Kebutuhan Non-Fungsional Cloud:** Menetapkan target latensi, batas memori, dan standar autentikasi.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Rekayasa Spesifikasi (*Spec Engineering*):** Menulis spesifikasi terstruktur (seperti `SPEC.md`) yang berfungsi sebagai sumber kebenaran tunggal bagi manusia maupun agen AI.
* **Pemodelan Konteks & Guardrails:** Mendefinisikan aturan keras (*hard constraints*) yang tidak boleh dilanggar sistem, misalnya aturan larangan menyimpan data sensitif tanpa enkripsi.


* **Gerbang Minim Error:** Pastikan setiap fitur di `SPEC.md` memiliki pasangan *Input → Aturan Validasi → Output Sukses → Respons Error*. Kebutuhan yang ambigu adalah penyebab umum *logic error*.


3. **Pembuatan atau Desain Algoritma:** Cegah bug struktural sebelum menulis baris kode pertama.
**Inti Akademik:** Menyusun alur logika penyelesaian masalah melalui *flowchart*, *pseudocode*, dan pemilihan struktur data.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Dekomposisi Modular:** Memecah alur menjadi fungsi atau layanan kecil dengan satu tanggung jawab jelas agar mudah dilacak saat terjadi kerusakan.
* **Desain Arsitektur Sistem & Data:** Merancang skema basis data, alur komunikasi antarmuka, dan efisiensi kompleksitas waktu serta ruang.
* **Security-by-Design & Review AI:** Mengidentifikasi celah keamanan sejak fase rancangan, lalu memanfaatkan AI untuk mengkritik kelemahan logika *pseudocode*.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Arsitektur Sistem & Orkestrasi Agen:** Memisahkan bagian logika yang bersifat deterministik (aturan pasti lewat kode biasa) dan bagian probabilistik (diproses model AI).
* **Desain Invarian Sistem:** Menentukan kondisi logis yang harus selalu bernilai benar sepanjang program berjalan sebagai dasar verifikasi otomatis.


* **Gerbang Minim Error:** Lakukan simulasi manual (*dry run*) pada *pseudocode* menggunakan data normal dan data ekstrem. Perbaiki celah logika di atas kertas karena biaya perbaikan di fase ini jauh lebih rendah daripada setelah kode selesai.


4. **Pemrograman:** Wajib memakai version control (Git) sejak awal.
**Inti Akademik:** Menerjemahkan algoritma ke dalam kode sumber sesuai sintaksis bahasa pemrograman yang dipilih.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Version Control & Branching:** Menggunakan `Git` dengan *commit* kecil dan deskriptif agar perubahan bermasalah mudah dikembalikan (*rollback*).
* **AI-Assisted Coding & Clean Code:** Menggunakan asisten AI untuk mempercepat kerangka dasar (*boilerplate*), sambil menerapkan tipe data ketat (*static typing*), *linter*, dan *formatter* otomatis.
* **Penulisan Tes Unit Paralel:** Menulis tes otomatis untuk setiap fungsi inti segera setelah fungsi selesai dibuat.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Sintesis Kode Terarah Spesifikasi:** Mengarahkan agen AI menghasilkan modul kode langsung dari `SPEC.md` dan kontrak antarmuka yang telah dikunci.
* **Audit & Verifikasi Paralel:** Peran pengembang bergeser ke peninjauan logika kritis, pencegahan dependensi rentan, dan pemastian kode tidak menyimpan asumsi tersembunyi.


* **Gerbang Minim Error:** Terapkan prinsip tanpa *copy-paste* buta—setiap fungsi hasil bantuan AI harus dipahami alur datanya, lolos pemeriksaan *linter/type-checker*, dan menangani kesalahan secara eksplisit (*error handling*).


5. **Pengujian Pemrograman:** Jangan lanjut ke rilis sebelum skenario normal dan ekstrem lolos.
**Inti Akademik:** Menguji program untuk memastikan keluaran sesuai rancangan dan bebas dari kesalahan sintaksis maupun logika.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Pengujian Berlapis Otomatis:** Menggabungkan *unit test* (uji fungsi kecil), *integration test* (uji keterhubungan database/API), dan *end-to-end test* (uji alur pengguna).
* **Validasi Keamanan (*DevSecOps*):** Menjalankan pemindaian otomatis terhadap celah keamanan kode, kebocoran kredensial, dan pustaka pihak ketiga yang rentan.
* **Eksplorasi Kasus Ekstrem dengan AI:** Menggunakan AI untuk membuatkan variasi data uji yang sering luput dari pengujian manual, termasuk teknik property-based testing dan contract testing.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Verifikasi Formal & Simulasi Adversarial:** Agen pengujian diproyeksikan menjalankan pembuktian matematis pada logika kritis serta simulasi serangan otomatis sebelum kode disetujui.
* **Audit Manusia (*Human-in-the-Loop*):** Pengembang fokus memverifikasi skenario bisnis bernilai tinggi dan menyetujui perubahan kritis berdasarkan bukti hasil pengujian.


* **Gerbang Minim Error:** Seluruh tes otomatis berstatus lulus, tidak ada peringatan keamanan tingkat tinggi, dan setiap *bug* yang pernah ditemukan sudah dibuatkan skrip tes permanen agar tidak muncul kembali (*regression test*).


6. **Dokumentasi:** Dijalankan paralel dengan kode dan rilis, bukan di akhir proyek.
**Inti Akademik:** Menyusun penjelasan cara kerja program, struktur fungsi, dan panduan penggunaan agar mudah dipahami orang lain.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Docs-as-Code & Living Documentation:** Menyimpan dokumentasi (`README.md`, catatan keputusan arsitektur/ADR, dan spesifikasi API) di repositori `Git` yang sama dengan kode sehingga selalu diperbarui bersamaan.
* **Rilis Berkelanjutan (*CI/CD*):** Menyatukan proses pembangunan (*build*), pengujian otomatis, pembuatan dokumentasi API, dan publikasi ke lingkungan produksi dalam satu alur otomatis.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Graf Pengetahuan Otomatis:** Sistem pengembangan diperkirakan mampu mengekstrak riwayat keputusan desain, relasi antar-modul, dan alasan perubahan kode secara otomatis menjadi dokumentasi interaktif.
* **Rilis Otonom Bertahap:** Penyebaran pembaruan ke sebagian kecil pengguna (*canary release*) dengan pembatalan otomatis jika metrik galat meningkat.


* **Gerbang Minim Error:** Uji dokumentasi dengan menjalankannya di lingkungan bersih—orang lain (atau Anda beberapa bulan kemudian) semestinya dapat memasang, menjalankan, dan menguji proyek hanya dari panduan `README.md`.


7. **Pemeliharaan:** Siklus iteratif yang kembali ke Tahap 2 atau Tahap 3.
**Inti Akademik:** Memperbaiki *bug* pasca-penggunaan dan menyesuaikan program terhadap perubahan kebutuhan.

* **Sub-Tahap Industri Global (Agile, Cloud & AI-Assisted):**
* **Observability & Pemantauan Proaktif:** Mengumpulkan *log* terstruktur, metrik performa, dan pelacakan permintaan (*tracing*) untuk mendeteksi anomali sebelum pengguna melapor.
* **Refactoring & Manajemen Utang Teknis:** Merapikan struktur kode secara berkala dan memperbarui dependensi agar sistem tetap stabil serta aman dalam jangka panjang.
* **Post-Mortem Tanpa Menyalahkan:** Mendokumentasikan akar penyebab insiden (*root cause analysis*) untuk memperbaiki proses pengujian di siklus berikutnya.


* **Sub-Tahap Proyeksi AI-Native (Menuju 2030):**
* **Operasi Penyembuhan Mandiri (*Self-Healing*):** Infrastruktur produksi diproyeksikan mampu mendiagnosis anomali, mengisolasi layanan bermasalah, dan mengusulkan perbaikan sementara (*patch*) secara otomatis untuk disetujui insinyur.
* **Audit Efisiensi & Tata Kelola Berkelanjutan:** Memantau biaya komputasi, keandalan perilaku model AI (*drift*), dan kepatuhan regulasi secara terus-menerus.


* **Gerbang Minim Error:** Jangan memperbaiki *bug* produksi secara langsung tanpa mengulangi siklus mini: **reproduksi error lewat tes gagal → perbaiki kode → pastikan tes lulus → catat perubahan di `Git**`.

---

> Bahasa C++ Merupakan bahasa C yang di kembangkan oleh **Bjarnes stroustrup** dari laboratirium Bell tahun 1983

> **AT&T** menciptakan bahsa C++ dan Rick Mascitti Menamainya

Kelebihan bahasa C++ dari C 
```
Pemrograman Berorientasi Objek (OOP)
Pemrograman Generik
Manajemen Memori & Sumber Daya Otomatis
Standard Template Library (STL)
Fleksibilitas Fungsi & Operator
Struktur, Keamanan, & Kompilasi Modern
```

# Latihan di [CPP.SH](https://cpp.sh/)

```
main /* Pintu masuk kebebasan mutlak */
{} /* apapun yang ada di dalam tanda kurung kurawal adalah area kebebasan dari struktur baku C++ */
main () /* () menandakan main adalah sebuah fungsi atau perintah*/
int main return 0; /* int dan return 0; adalah status kepada mesin mencapai nilai 0 (sukses tanpa masalah)*/
```

**Struktur urutan Lurus** <br>
C++ mengeksekusi ; secara berurutan dari atas ke bawah di dalam dokumen program <br>
**Struktur cabang** <br>
Mengambil keputusan if (jika), else (selain itu), atau switch (sakelar pilihan). dengan cara melompati ***Diskrit*** <br>
**Struktur Pengulangan atau Looping** <br>
Mirip seperti mengambil keputusan namun while (selama), for (untuk rentang tertentu), atau do-while. juga dengan cara melompati ***Diskrit*** <br>
**Struktur Pembungkus / Modularitas** <br>
Pembungkus Tindakan (Function / Fungsi) <br>
Pembungkus Data (struct / class) <br>

> Preprocessor Directive ****#**** bukan file header ;)
Temukan lebih banyak di [CPP](https://cppreference.com/cpp/header)
<!-- END_INCLUDE -->

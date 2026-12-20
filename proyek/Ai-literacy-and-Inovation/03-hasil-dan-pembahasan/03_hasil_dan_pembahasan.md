## 3. Hasil dan Pembahasan

![Bagian](https://img.shields.io/badge/Bagian-3._Hasil_dan_Pembahasan-blue?style=flat-square)
![Progres](https://img.shields.io/badge/Progres-50%25_(15%25%2F30%25)-yellow?style=flat-square)
![Target Lanjutan](https://img.shields.io/badge/Target_Lanjutan-Achmad_%26_Winarto-orange?style=flat-square)

### 3.1 Kerangka Kompetensi dan Fondasi Teknis Literasi AI

Inovasi pembelajaran berbasis AI menuntut pemahaman lintas lapisan, mulai dari bahan baku data hingga mekanisme probabilistik model generatif. Sintesis keterkaitan antara dimensi literasi AI dan cakupan materi Modul Sesi 1–7 dirangkum dalam Tabel 1.

**Tabel 1.** Pemetaan Kerangka Kompetensi Literasi AI terhadap Fondasi Materi Sesi 1–7

| Dimensi Literasi AI (Ng dkk., 2021) | Kompetensi Kunci (Long & Magerko, 2020; Modul Sesi 1–7) | Peran Strategis dalam Pembelajaran |
| :--- | :--- | :--- |
| **1. *Know & Understand AI*** | Membedakan ANI vs AGI/ASI, meluruskan miskonsepsi, memahami representasi numerik data, paradigma ML, dan spektrum algoritma (*White-Box* vs *Black-Box*). | Mencegah ekspektasi keliru dan menumbuhkan kesadaran bahwa AI bekerja berbasis pola statistik, bukan pemahaman makna seperti manusia. |
| **2. *Use & Apply AI*** | Memilih perangkat GenAI secara selektif, menyusun anatomi 6 komponen *prompt*, menerapkan *Few-Shot*, *Chain-of-Thought* (CoT), dan iterasi. | Meningkatkan ketajaman eksplorasi materi, penyusunan kerangka studi, dan personalisasi latihan belajar. |
| **3. *Evaluate & Create AI*** | Mengaudit kualitas dan keterwakilan data, merancang skenario tutor Sokratik/Feynman, serta melakukan *lateral reading* dan validasi DOI. | Menjamin keluaran pembelajaran akurat, bebas sitasi fiktif, dan menghasilkan karya akademik orisinal. |
| **4. *AI Ethics*** | Menerapkan 6 pilar etika AI, *Safe Prompting* (perlindungan PII & antisipasi *prompt injection*), prinsip *Human-in-the-Loop*, serta kepatuhan hukum & deklarasi AI. | Melindungi integritas akademik, keamanan privasi data sivitas akademika, dan keberlanjutan lingkungan. |

Tiga pilar pemahaman teknis berikut menjadi dasar penguasaan dimensi *Know and Understand AI*:

#### a. Data sebagai Bahan Baku dan Risiko *Data Cascades*
Berbeda dengan pemrograman tradisional berbasis aturan eksplisit *if–then*, *machine learning* membangun model secara otomatis dari pengalaman berupa data (Jordan & Mitchell, 2015). Karena komputer hanya mengolah angka, data tidak terstruktur dikonversi ke bentuk numerik: teks dipecah menjadi token dan vektor *embedding*, gambar diubah menjadi kisi piksel RGB bernilai 0–255 (citra $1000 \times 1000$ piksel memuat sekitar 3 juta angka), serta suara direpresentasikan sebagai gelombang dan spektrogram (LeCun dkk., 2015).

Paradigma belajar mencakup *supervised*, *unsupervised*, *reinforcement*, dan *self-supervised learning* pada LLM. Pemahaman tahap pelatihan versus inferensi melatih pengguna mengenali risiko *overfitting* (menghafal data latih namun buruk pada data baru) maupun *underfitting*, serta mengaudit lima dimensi kualitas data: akurasi, kelengkapan, konsistensi, keterkinian, dan keterwakilan. Temuan Sambasivan dkk. (2021) terhadap 53 praktisi AI membuktikan bahwa 92% praktisi pernah mengalami minimal satu *data cascade* (efek berantai kegagalan akibat masalah data) dan 45,3% mengalami dua kali atau lebih.

#### b. Pergeseran Paradigma Algoritma dan *Explainable AI* (XAI)
Kebangkitan AI statistik ditopang tiga pilar: data masif (*Big Data*), daya komputasi (GPU, TPU, dan *cloud computing*), serta evolusi algoritma dari ML ke *Deep Learning* hingga GenAI. Empat keluarga algoritma utama menunjukkan spektrum transparansi yang berbeda:
- **Sistem Pakar:** Berbasis aturan *IF-THEN* (*white-box*), namun terkendala *knowledge bottleneck*.
- **Pohon Keputusan:** Berbasis entropi dan *information gain* (*white-box*) untuk klasifikasi terstruktur.
- **Jaringan Saraf Tiruan / *Deep Learning*:** Menggunakan *backpropagation* multi-lapis, unggul pada data tidak terstruktur namun bersifat *black-box*.
- **Algoritma Genetika:** Berbasis seleksi, persilangan, dan mutasi untuk optimasi kombinatorial.

Sifat *black-box* pada model modern inilah yang mendorong pentingnya *Explainable AI* (XAI) agar keputusan algoritma dapat dipahami dan dipercaya manusia (Miller, 2019).

#### c. Cara Kerja Probabilistik *Generative AI* dan LLM
*Generative AI* merupakan cabang *deep learning* yang menciptakan rangkaian konten baru dengan menebak elemen berikutnya berdasarkan probabilitas yang dipelajari dari data latih. *Large Language Model* (LLM) modern bertumpu pada arsitektur *Transformer* (Vaswani dkk., 2017) yang memanfaatkan mekanisme *Self-Attention* secara paralel:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

dengan $Q$ (*Query*), $K$ (*Key*), dan $V$ (*Value*) menghitung derajat keterikatan semantik antartoken. Pelatihan LLM melalui tiga tahap: *Pre-training*, *Supervised Fine-Tuning* (SFT), dan *Alignment* (RLHF/DPO) demi keluaran yang *Helpful, Honest, dan Harmless*. Pemanfaatan praktisnya dioptimalkan melalui rekayasa *prompt*, *Retrieval-Augmented Generation* (RAG) untuk menekan halusinasi dengan dokumen eksternal, serta *Parameter-Efficient Fine-Tuning* (PEFT/LoRA) yang menghemat memori GPU hingga 80–90%.

---

### 3.2 Kerangka Awal Inovasi Penggunaan AI dalam Pembelajaran

Berdasarkan Modul Sesi 4 dan Sesi 5 serta tinjauan Kasneci dkk. (2023), peran GenAI dalam ekosistem perguruan tinggi terbagi secara komplementer: bagi **mahasiswa**, GenAI berfungsi sebagai alat bantu awal (*scaffolding*) yang hasilnya wajib dianalisis dan difinalisasi mandiri; sedangkan bagi **dosen**, GenAI mendukung penyusunan materi ajar, diferensiasi pembelajaran, serta asistensi pemeriksaan tugas.

Dua instrumen literasi kunci yang memicu inovasi pedagogis pada tahap ini adalah:
- **Rekayasa *Prompt* Terstruktur:** Menyusun spesifikasi tugas melalui enam komponen anatomi (*Role*, *Task*, *Context*, *Constraints*, *Few-Shot*, dan *Format Output*) disertai teknik *Chain-of-Thought* (CoT) agar penalaran langkah demi langkah bertindak sebagai memori kerja (*working memory*) dalam analisis kompleks.
- **AI sebagai Tutor Belajar Personal:** Menggeser pola penggunaan pasif menjadi pembelajaran aktif melalui **Metode Sokratik** (AI membimbing dengan satu pertanyaan pemandu dalam satu waktu tanpa langsung memberi jawaban akhir) dan **Teknik Feynman** (mahasiswa menjelaskan ulang konsep dengan kata-kata sendiri untuk dievaluasi celah logikanya oleh AI).

> [!NOTE]
> **Slot Tahap Lanjutan (Sisa 15% — Target: Achmad Burhannuddin & Winarto)**
> Ruang lingkup yang akan dilengkapi pada tahap pasca-UTS:
> - Analisis komparatif penerapan nyata minimal tiga perangkat Generative AI dalam skenario perkuliahan (fungsi, keunggulan, batas teknis, dan kebijakan data).
> - Studi kasus portofolio iterasi *prompt* (perbandingan kualitas keluaran sebelum dan sesudah penerapan anatomi *prompt* dan CoT) serta refleksi praktik klasifikasi tanpa kode (*Google Teachable Machine*) lintas program studi.
> - Integrasi temuan dan kerangka inovasi pembelajaran dari modul-modul perkuliahan setelah Sesi 7 hingga akhir semester lanjutan.
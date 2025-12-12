# 🚀 Robust YouTube Downloader CLI (Python)

Tools berbasis Command Line Interface (CLI) untuk mendownload video YouTube dengan stabilitas tinggi. Dibangun menggunakan Python dan library `yt-dlp`, tools ini mendukung pemilihan resolusi (hingga 4K), ekstraksi audio, dan fitur **Smart Resume** (anti-gagal saat internet putus).

---

## 🏗️ Arsitektur & Teknologi

Tools ini bekerja sebagai "Wrapper" atau penghubung pintar antara User dengan engine download core.

### Tech Stack
1.  **Core Language:** Python 3.x
2.  **Download Engine:** [yt-dlp](https://github.com/yt-dlp/yt-dlp) (Fork dari youtube-dl yang lebih aktif dan cepat).
3.  **Media Processor:** [FFmpeg](https://ffmpeg.org/) (Wajib untuk menggabungkan Video+Audio pada resolusi 1080p ke atas).

### Cara Kerja (Technical Flow)
YouTube menggunakan teknologi **DASH (Dynamic Adaptive Streaming over HTTP)** untuk resolusi tinggi (1080p+). Artinya, file Video dan Audio dipisah untuk menghemat bandwidth.

1.  **Request:** Script meminta metadata video dari URL yang diinput.
2.  **Selection:** Script memfilter stream terbaik sesuai batas resolusi yang dipilih user (misal: `height<=1080`).
3.  **Download:**
    * Jika 720p ke bawah: Mendownload 1 file utuh.
    * Jika 1080p ke atas: Mendownload 1 file Video (bisu) & 1 file Audio secara terpisah.
4.  **Merging:** Setelah download selesai, **FFmpeg** akan menggabungkan (muxing) Video dan Audio menjadi satu file `.mp4` atau `.mkv` utuh.
5.  **Error Handling:** Jika koneksi putus, script menangkap sinyal error dan menawarkan opsi *Retry* tanpa menghapus cache `.part` yang sudah terunduh.

---

## 🔄 Alur Program (User Flow)

```text
[START]
   │
   ├── 1. Input URL Video
   │      (Validasi: URL tidak boleh kosong)
   │
   ├── 2. Konfigurasi Folder Output
   │      (Default: ./downloads atau Custom Path)
   │      (Auto-create folder jika belum ada)
   │
   ├── 3. Pilih Mode Download
   │      ├── Mode 1: Video + Suara (Merge)
   │      ├── Mode 2: Video Only (Raw Footage)
   │      └── Mode 3: Audio Only (MP3)
   │
   ├── 4. Pilih Resolusi (Jika Mode 1 atau 2)
   │      (720p / 1080p / 2K / 4K)
   │
   ├── [PROSES DOWNLOAD]
   │      ├── Menggunakan yt-dlp engine
   │      ├── Menampilkan Progress Bar
   │      │
   │      └── KONDISI: INTERNET ERROR?
   │             ├── YA: Pause -> Tanya User (Retry Y/N?) -> Resume Download
   │             └── TIDAK: Lanjut sampai 100%
   │
   ├── [MERGING] (Jika perlu, via FFmpeg)
   │
   └── [FINISH] -> File tersimpan -> Loop kembali ke Awal
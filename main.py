import os
import yt_dlp
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_download_path():
    print("\n" + "="*50)
    print(" 📂 KONFIGURASI FOLDER OUTPUT")
    print("="*50)
    default_path = os.path.join(os.getcwd(), 'downloads')
    print(f"Tekan ENTER untuk default: {default_path}")
    print("Atau paste path folder tujuan Anda di bawah:")
    path = input(">> Path: ").strip()
    path = path.replace('"', '').replace("'", "")
    if not path: path = default_path
    if not os.path.exists(path):
        try:
            os.makedirs(path)
        except:
            return None     
    return path

def get_resolution_limit():
    print("\n" + "-"*30)
    print(" 📺 PILIH MAX RESOLUSI")
    print("-" * 30)
    print("1. 720p  (Hemat)")
    print("2. 1080p (Standar)")
    print("3. 1440p (2K)")
    print("4. 2160p (4K)")
    choice = input(">> Pilih (1-4): ").strip()
    if choice == '1': return 720
    elif choice == '2': return 1080
    elif choice == '3': return 1440
    elif choice == '4': return 2160
    else: return 1080

def main():
    while True: 
        clear_screen()
        print("="*60)
        print(" 🚀 YOUTUBE DOWNLOADER CLI (Auto-Resume)")
        print("="*60)

        # 1. INPUT DATA (Hanya sekali di awal)
        url = input(">> Masukkan Link URL (atau 'q' untuk keluar): ").strip()
        if url.lower() == 'q': break
        if not url: continue

        save_path = get_download_path()
        if not save_path: continue

        print("\n" + "="*50)
        print(" ⚙️  PILIH TIPE DOWNLOAD")
        print("="*50)
        print("1. Video + Suara")
        print("2. Video Saja (Bisu)")
        print("3. Audio Saja")
        mode_choice = input(">> Pilih (1/2/3): ").strip()

        # Konfigurasi disiapkan DI SINI (Sebelum loop retry)
        ydl_opts = {
            'outtmpl': os.path.join(save_path, '%(title)s [%(id)s].%(ext)s'),
            'noplaylist': True,
            'retries': 10,
            'fragment_retries': 10,
            # Fitur continue: jika file .part ada, dia lanjut download, tidak ulang dari 0
            'continuedl': True, 
            'progress_hooks': [lambda d: print(f"Status: {d['status']} | Progress: {d.get('_percent_str', 'N/A')}", end='\r')],
        }

        # Simpan info resolusi untuk ditampilkan saat retry
        res_info = "Audio Only"
        if mode_choice in ['1', '2']:
            res_limit = get_resolution_limit()
            res_info = f"Max {res_limit}p"
            if mode_choice == '1':
                ydl_opts['format'] = f"bestvideo[height<={res_limit}]+bestaudio/best[height<={res_limit}]"
            elif mode_choice == '2':
                ydl_opts['format'] = f"bestvideo[height<={res_limit}]"
        elif mode_choice == '3':
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3','preferredquality': '192',}]

        # 2. EKSEKUSI & RETRY LOOP
        while True:
            try:
                print("\n" + "-" * 60)
                print(f"📥 MEMPROSES DOWNLOAD...")
                print(f"   🎯 Path : {save_path}")
                print(f"   📺 Mode : {res_info}")
                print("-" * 60)
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])
                
                print("\n\n" + "="*50)
                print(f"✅ SUKSES! File tersimpan.")
                print("="*50)
                input("\nTekan Enter untuk lanjut ke video baru...")
                break # Keluar dari loop retry jika sukses

            except Exception as e:
                print("\n\n" + "!"*50)
                print("❌ KONEKSI TERPUTUS / ERROR")
                print("!"*50)
                print(f"Info: {e}")
                
                # Di sini kuncinya: Variabel url, save_path, ydl_opts MASIH ADA di memori
                retry = input("\n🔄 Coba lagi dengan settingan yang sama? (y/n): ").lower()
                
                if retry == 'y':
                    print("\n⏳ Mengulangi proses dalam 2 detik...")
                    time.sleep(2)
                    continue # Kembali ke awal 'try' dengan settingan yang sama
                else:
                    break # Kembali ke menu utama (Input URL baru)

if __name__ == "__main__":
    main()
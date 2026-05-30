import threading
import time
import random

sisa_tiket = 5
ticket_lock = threading.Lock()

def beli_tiket_aman(nama_pembeli):
    global sisa_tiket
    
    print(f"[{nama_pembeli}] Datang dan mencoba mengantre...")
    
    ticket_lock.acquire()
    try:
        print(f"--> [{nama_pembeli}] Berhasil masuk loket. Mengecek sisa tiket...")
        time.sleep(random.uniform(0.1, 0.3))
        
        if sisa_tiket > 0:
            print(f"=== [{nama_pembeli}] Tiket TERSEDIA. Memproses pembayaran... ===")
            time.sleep(random.uniform(0.1, 0.2))
            
            sisa_tiket -= 1
            print(f" SUCCESS: [{nama_pembeli}] BERHASIL membeli tiket! (Sisa tiket: {sisa_tiket})")
        else:
            print(f" FAILED: [{nama_pembeli}] GAGAL membeli. Tiket sudah habis!")
            
    finally:
        print(f"[{nama_pembeli}] Keluar dari loket.\n")
        ticket_lock.release()

pembeli_list = [f"Pembeli-{i+1}" for i in range(8)]
threads = []

print("=== MEMULAI SIMULASI DEGAN SINKRONISASI (MUTEX LOCK) ===")
print(f"Total tiket awal: {sisa_tiket}\n")

for p in pembeli_list:
    t = threading.Thread(target=beli_tiket_aman, args=(p,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"Simulasi selesai. Sisa tiket akhir di sistem: {sisa_tiket}")
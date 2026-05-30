import threading
import time
import random

sisa_tiket = 5

def beli_tiket(nama_pembeli):
    global sisa_tiket
    
    print(f"[{nama_pembeli}] Sedang mengecek sisa tiket...")
    
    time.sleep(random.uniform(0.1, 0.5)) 
    
    if sisa_tiket > 0:
        print(f"=== [{nama_pembeli}] Tiket TERSEDIA. Memproses pembayaran... ===")
        time.sleep(random.uniform(0.1, 0.3)) 
        
        sisa_tiket -= 1
        print(f"--> [{nama_pembeli}] BERHASIL membeli tiket! (Sisa tiket sekarang: {sisa_tiket})")
    else:
        print(f"X [{nama_pembeli}] GAGAL membeli. Tiket sudah habis!")

pembeli_list = [f"Pembeli-{i+1}" for i in range(8)]
threads = []

print("=== MEMULAI SIMULASI TANPA SINKRONISASI (RACE CONDITION) ===")
print(f"Total tiket awal: {sisa_tiket}\n")

for p in pembeli_list:
    t = threading.Thread(target=beli_tiket, args=(p,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"\nSimulasi selesai. Sisa tiket akhir di sistem: {sisa_tiket}")
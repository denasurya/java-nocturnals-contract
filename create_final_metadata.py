import json
import os

# --- PENGATURAN PENTING ---
# 1. Ganti tulisan di dalam tanda kutip dengan CID folder GAMBAR Anda dari Pinata
IMAGES_CID = "bafybeie4ikq7ktnm5lwflv7a3rz467xocqpaxbvyoijeivn6elxu3zek24"

# 2. Pastikan daftar nama file ini sesuai dengan urutan gambar Anda (01.jpg, 02.jpg, dst)
image_filenames = [
    "01_Garuda_1.jpg", "02_Garuda_2.jpg", "03_Badak_1.jpg",
    "04_Badak_2.jpg", "05_leopard_1.jpg", "06_leopard_2.jpg",
    "07_BurungHantu_1.jpg", "08_BurungHantu_2.jpg",
    "09_BurungHantu_3.jpg", "10_Kukang_1.jpg"
]
# ---------------------------

# Membuat folder output jika belum ada
output_folder = "metadata_final"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Membaca file metadata.json yang berisi nama dan deskripsi
with open('metadata.json', 'r') as f:
    original_metadata = json.load(f)

# Memastikan jumlah data cocok
if len(original_metadata) != len(image_filenames):
    print("Error: Jumlah item di metadata.json tidak cocok dengan jumlah nama file gambar.")
else:
    print(f"Membuat {len(original_metadata)} file metadata di folder '{output_folder}'...")

    for item in original_metadata:
        token_id = item['token_id']
        
        # Membuat struktur data JSON yang baru dan lengkap
        final_json = {
            "name": item['name'],
            "description": item['description'],
            "image": f"ipfs://{IMAGES_CID}/{image_filenames[token_id - 1]}"
        }
        
        # Menulis ke file baru (1.json, 2.json, dst.)
        with open(f'{output_folder}/{token_id}.json', 'w') as outfile:
            json.dump(final_json, outfile, indent=4)

    print("\nSelesai! Semua file metadata final telah dibuat.")
    print(f"Langkah selanjutnya: unggah folder '{output_folder}' ke Pinata.")
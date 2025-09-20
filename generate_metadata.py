# Impor library yang kita butuhkan
import google.generativeai as genai
import json
import time

# --- PENGATURAN PENTING ---
# Ganti dengan Kunci API Anda yang sebenarnya di dalam tanda kutip
YOUR_API_KEY = "AIzaSyD3sgkfI0IHBgrTIVjssUomhcndLuYRUWo"

# === BAGIAN YANG DISESUAIKAN DENGAN FILE ANDA ===
# Daftar ini sekarang cocok dengan urutan dan nama file gambar Anda.
image_subjects = [
    "Garuda versi 1",
    "Garuda versi 2",
    "Badak versi 1",
    "Badak versi 2",
    "Leopard Cat (Kucing Hutan) versi 1",
    "Leopard Cat (Kucing Hutan) versi 2",
    "Burung Hantu versi 1",
    "Burung Hantu versi 2",
    "Burung Hantu versi 3",
    "Kukang"
]
# ===============================================

print("Memulai proses pembuatan metadata...")

# Konfigurasi API
genai.configure(api_key=YOUR_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

# Tempat untuk menyimpan semua hasil metadata
all_metadata = []

# Looping untuk setiap subjek gambar
for index, subject in enumerate(image_subjects):
    token_id = index + 1
    print(f"({token_id}/10) Membuat metadata untuk: {subject}...")

    # Merancang prompt yang spesifik untuk Gemini
    prompt = f"""
    Anda adalah seorang penulis kreatif untuk sebuah koleksi NFT bernama "Java Nocturnals: Neon-Punk".
    Saya memiliki sebuah karya seni digital yang menggambarkan "{subject}".
    Tolong hasilkan output HANYA dalam format JSON yang valid.
    JSON tersebut harus memiliki dua kunci: "name" dan "description".
    - "name": Buat nama yang keren, artistik, dan singkat (maksimal 4 kata).
    - "description": Buat deskripsi puitis dan evocatif tentang makhluk ini dalam dunia neon-punk (maksimal 2 kalimat).
    
    Contoh output JSON:
    {{
        "name": "Nama Keren di Sini",
        "description": "Deskripsi puitis di sini."
    }}
    """

    try:
        # Mengirim prompt ke model Gemini
        response = model.generate_content(prompt)
        
        # Membersihkan dan memproses respons agar menjadi JSON yang valid
        cleaned_response = response.text.strip().replace("```json", "").replace("```", "").strip()
        metadata_json = json.loads(cleaned_response)

        # Menambahkan ID token ke metadata
        metadata_json['token_id'] = token_id
        
        # Menyimpan hasilnya
        all_metadata.append(metadata_json)
        
        # Jeda sejenak agar tidak melebihi batas permintaan API
        time.sleep(2) 

    except Exception as e:
        print(f"Gagal membuat metadata untuk {subject}. Error: {e}")
        # Jika gagal, tambahkan data kosong agar urutan tidak rusak
        all_metadata.append({
            "token_id": token_id,
            "name": f"Gagal - {subject}",
            "description": "Proses pembuatan gagal."
        })

# Menyimpan semua metadata ke dalam satu file
output_file = 'metadata.json'
with open(output_file, 'w') as f:
    json.dump(all_metadata, f, indent=4)

print("\nProses Selesai!")
print(f"Semua metadata telah berhasil disimpan di file: {output_file}")
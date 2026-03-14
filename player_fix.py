import pandas as pd
import os

def process_player_data(input_file, output_file):
    print(f"🚀 Memproses data battle player dari: {input_file}...")
    
    # 1. Load Data
    if not os.path.exists(input_file):
        print(f"❌ Error: File {input_file} tidak ditemukan!")
        return

    # Load CSV mentah
    df = pd.read_csv(input_file, low_memory=False)

    # 2. Seleksi Kolom Strategis (Kita buang kolom URL gambar agar file ringan)
    # Kita fokus ke: Waktu, Arena, Nama Player, Crowns, dan Level Kartu
    base_info = [
        'battleTime', 'arena_name', 'gameMode_name', 
        'team_0_name', 'team_0_startingTrophies', 'team_0_crowns',
        'opponent_0_name', 'opponent_0_startingTrophies', 'opponent_0_crowns'
    ]
    
    # Ambil kolom nama kartu dan level (untuk 8 kartu pertama team_0)
    card_info = []
    for i in range(8):
        card_info.append(f'team_0_cards_{i}_name')
        card_info.append(f'team_0_cards_{i}_level')
        card_info.append(f'team_0_cards_{i}_evolutionLevel')

    # Gabungkan semua kolom yang ingin disimpan
    columns_to_keep = base_info + card_info
    
    # Pastikan hanya kolom yang benar-benar ada di CSV yang diambil
    existing_cols = [col for col in columns_to_keep if col in df.columns]
    df_final = df[existing_cols].copy()

    # 3. Urutkan berdasarkan Waktu Pertandingan terbaru
    if 'battleTime' in df_final.columns:
        df_final = df_final.sort_values(by='battleTime', ascending=False)

    # 4. Export ke Excel
    output_filename = f"{output_file}.xlsx"
    print(f"📁 Menyimpan data battle rapi ke: {output_filename}")
    
    # Simpan ke format .xlsx
    df_final.to_excel(output_filename, index=False)
    
    print(f"✅ BERHASIL! File '{output_filename}' siap dianalisis.")

if __name__ == "__main__":
    # Nama file input 
    input_csv = 'Player_Clash_Royale.csv'
    # Nama file output 
    output_name = 'Player_Fix'
    
    process_player_data(input_csv, output_name)
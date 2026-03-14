import pandas as pd
import os

def process_clan_data(input_file, output_file):
    print(f"🚀 Memproses data klan dari: {input_file}...")
    
    # 1. Load Data
    if not os.path.exists(input_file):
        print(f"❌ Error: File {input_file} tidak ditemukan!")
        return

    # Load CSV mentah
    df = pd.read_csv(input_file)

    # 2. Seleksi Kolom 
    columns_to_keep = [
        'season_id',
        'clan_name',
        'clan_rank',
        'player_name',
        'player_tag',
        'player_fame',
        'player_contribution',
        'player_boat_attacks',
        'player_decks_used',
        'clan_fame'
    ]
    
    # Pastikan hanya kolom yang ada di file yang diambil
    existing_cols = [col for col in columns_to_keep if col in df.columns]
    df_final = df[existing_cols].copy()

    # 3. Urutkan berdasarkan Player Fame Tertinggi
    if 'player_fame' in df_final.columns:
        df_final = df_final.sort_values(by='player_fame', ascending=False)

    # 4. Export ke Excel
    print(f"📁 Menyimpan tabel rapi ke: {output_file}")
    
    # Simpan ke format .xlsx
    df_final.to_excel(output_file, index=False)
    
    print(f"✅ BERHASIL! File '{output_file}' telah dibuat.")

if __name__ == "__main__":
    # Nama file input 
    input_csv = 'Clan_Clash_Royale.csv'
    # Nama file output 
    output_excel = 'Clan_Fix.xlsx'
    
    process_clan_data(input_csv, output_excel)
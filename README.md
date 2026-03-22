# ⚔️ Clash Royale Data Analysis & Prediction

Proyek ini bertujuan untuk melakukan analisis mendalam terhadap data klan dan pemain dalam game Clash Royale. Di dalamnya terdapat proses pembersihan data (*data cleaning*), transformasi data, hingga implementasi model prediksi menggunakan Python.

---

## 📊 Daftar Data & File
Proyek ini mengelola beberapa dataset utama dan skrip pemrosesan:

### 1. Raw Data & Cleaned Data
* **`Clan_Clash_Royale.csv`**: Dataset mentah yang berisi informasi statistik klan.
* **`Player_Clash_Royale.csv`**: Dataset mentah yang berisi statistik performa pemain.
* **`Clan_Fix.xlsx` & `Player_Fix.xlsx`**: Hasil akhir data yang telah dibersihkan dan siap digunakan untuk analisis lebih lanjut.

### 🐍 Python Scripts (Processing & ML)
* **`clan_fix.py`**: Skrip pembersihan data khusus untuk statistik klan.
* **`player_fix.py`**: Skrip pembersihan data khusus untuk profil dan performa pemain.
* **`Prediction_Clash_Royale.py`**: Modul utama untuk melakukan prediksi (misal: prediksi kemenangan atau tren performa) berdasarkan dataset yang ada.

---

## ⚙️ Alur Kerja (Workflow)
1. **Data Gathering**: Mengumpulkan data klan dan pemain dalam format CSV.
2. **Data Cleaning**: Menjalankan `clan_fix.py` dan `player_fix.py` untuk menangani *missing values*, duplikasi, atau format data yang tidak konsisten.
3. **Data Storage**: Menyimpan data bersih ke dalam format Excel (`.xlsx`) agar mudah ditinjau secara manual.
4. **Machine Learning/Prediction**: Menggunakan data bersih untuk menjalankan model prediksi di `Prediction_Clash_Royale.py`.

---

## 🛠️ Tech Stack
* **Language:** [Python 3.x](https://www.python.org/)
* **Libraries:** Pandas, NumPy, Scikit-Learn (untuk prediksi), Openpyxl.
* **Data Format:** CSV & Excel.

---

## 🚀 Cara Menjalankan
1. Pastikan library yang dibutuhkan sudah terinstal:
   ```bash
   pip install pandas numpy scikit-learn openpyxl

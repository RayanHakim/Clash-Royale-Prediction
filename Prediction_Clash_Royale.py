import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Konfigurasi Halaman
st.set_page_config(page_title="Clash Royale AI Predictor", page_icon="👑", layout="wide")

# Fungsi Load Data
@st.cache_data
def load_data(file_path):
    if os.path.exists(file_path):
        return pd.read_excel(file_path)
    return None

# --- UI UTAMA ---
st.title("👑 Clash Royale Intelligence System")
st.markdown("Dashboard AI untuk prediksi performa Clan War dan peluang kemenangan Battle.")

# Sidebar Navigasi
menu = st.sidebar.selectbox("Pilih Menu:", ["Home", "Clan War Prediction", "Player Battle Prediction"])

# --- MENU 1: HOME ---
if menu == "Home":
    st.write("### 👋 Selamat Datang di Arena, Rayan!")
    st.info("Gunakan navigasi di sebelah kiri untuk mulai memprediksi.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("#### 🛡️ Clan War Predictor")
        st.write("Memprediksi perolehan **Fame** berdasarkan keaktifan deck.")
    with col2:
        st.write("#### ⚔️ Win Probability")
        st.write("Memprediksi kemenangan dengan logika **Strength Ratio**.")

# --- MENU 2: CLAN WAR PREDICTION ---
elif menu == "Clan War Prediction":
    st.header("🛡️ Clan War Fame Predictor")
    df_clan = load_data('Clan_Fix.xlsx')

    if df_clan is not None:
        X = df_clan[['player_decks_used', 'player_boat_attacks']]
        y = df_clan['player_fame']
        model_clan = RandomForestRegressor(n_estimators=50, random_state=42)
        model_clan.fit(X, y)

        col1, col2 = st.columns([1, 1])
        with col1:
            st.subheader("📝 Input Rencana Perang")
            val_decks = st.number_input("Decks Used:", min_value=0, max_value=16, value=4)
            val_attacks = st.number_input("Boat Attacks:", min_value=0, max_value=4, value=0)
            
            if st.button("🚀 Prediksi Fame"):
                prediction = model_clan.predict([[val_decks, val_attacks]])
                st.metric("Estimasi Fame Points", f"{prediction[0]:.0f} Pts")
                st.balloons()

        with col2:
            st.subheader("📊 Feature Importance (Clan)")
            importances = pd.Series(model_clan.feature_importances_, index=X.columns)
            fig, ax = plt.subplots()
            importances.plot(kind='barh', ax=ax, color='#3498db')
            st.pyplot(fig)
    else:
        st.error("❌ File 'Clan_Fix.xlsx' tidak ditemukan!")

# --- MENU 3: PLAYER BATTLE PREDICTION ---
elif menu == "Player Battle Prediction":
    st.header("⚔️ Player Win Probability")
    df_player = load_data('Player_Fix.xlsx')

    if df_player is not None:
        # --- Preprocessing Cerdas ---
        card_cols = [f'team_0_cards_{i}_level' for i in range(8) if f'team_0_cards_{i}_level' in df_player.columns]
        df_player['avg_level'] = df_player[card_cols].mean(axis=1)
        df_player['is_win'] = (df_player['team_0_crowns'] > df_player['opponent_0_crowns']).astype(int)
        
        # Logika Tambahan: Rasio kekuatan (Level per 1000 Trophy)
        # Ini membantu AI paham kalau Level Tinggi di Trophy Rendah itu sangat kuat
        df_player['strength_ratio'] = df_player['avg_level'] / ((df_player['team_0_startingTrophies'] / 1000) + 1)

        X = df_player[['team_0_startingTrophies', 'avg_level', 'strength_ratio']].dropna()
        y = df_player.loc[X.index, 'is_win']

        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X, y)

        col1, col2 = st.columns([1, 1])
        with col1:
            st.subheader("📝 Input Statistik Battle")
            u_trophy = st.slider("Trophy Kamu:", 0, 12000, 5000)
            u_level = st.slider("Rata-rata Level Kartu:", 1.0, 15.0, 11.0, 0.1)
            
            # Hitung rasio untuk input user
            u_ratio = u_level / ((u_trophy / 1000) + 1)

            if st.button("🔮 Cek Peluang Menang"):
                prob = clf.predict_proba([[u_trophy, u_level, u_ratio]])[0][1]
                st.write(f"### Peluang Menang: {prob*100:.2f}%")
                st.progress(prob)
                
                if prob > 0.7: st.success("🔥 Sangat Berpeluang Menang!")
                elif prob > 0.4: st.warning("⚖️ Pertandingan Sengit!")
                else: st.error("⚠️ Lawan Terlalu Kuat!")

        with col2:
            st.subheader("📊 Faktor Penentu Kemenangan")
            # Grafik Faktor yang paling mempengaruhi model
            feat_importances = pd.Series(clf.feature_importances_, index=X.columns)
            fig, ax = plt.subplots()
            sns.barplot(x=feat_importances.values, y=feat_importances.index, ax=ax, palette="viridis")
            ax.set_title("Apa yang Paling Dilihat AI?")
            st.pyplot(fig)
            st.info("Jika 'strength_ratio' paling tinggi, berarti AI sudah memprioritaskan Level Kartu kamu terhadap Trophy.")

    else:
        st.error("❌ File 'Player_Fix.xlsx' tidak ditemukan!")

# Footer
st.sidebar.markdown("---")
st.sidebar.write("Rayan's Clash Royale Predictor")
import random
import streamlit as st

st.set_page_config(page_title="Batu Gunting Kertas", page_icon="✊", layout="centered")

PILIHAN = {
    "Batu": "✊",
    "Gunting": "✌️",
    "Kertas": "✋",
}

# Aturan: kunci mengalahkan nilai
MENANG_ATAS = {
    "Batu": "Gunting",
    "Gunting": "Kertas",
    "Kertas": "Batu",
}


def init_state():
    defaults = {
        "menang": 0,
        "kalah": 0,
        "seri": 0,
        "riwayat": [],
        "hasil_terakhir": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def tentukan_pemenang(pemain, komputer):
    if pemain == komputer:
        return "seri"
    if MENANG_ATAS[pemain] == komputer:
        return "menang"
    return "kalah"


def main_ronde(pilihan_pemain):
    pilihan_komputer = random.choice(list(PILIHAN.keys()))
    hasil = tentukan_pemenang(pilihan_pemain, pilihan_komputer)

    st.session_state[hasil] += 1
    st.session_state.hasil_terakhir = (pilihan_pemain, pilihan_komputer, hasil)
    st.session_state.riwayat.insert(
        0, f"{PILIHAN[pilihan_pemain]} {pilihan_pemain} vs "
           f"{PILIHAN[pilihan_komputer]} {pilihan_komputer} → {hasil.upper()}"
    )


def reset_game():
    st.session_state.menang = 0
    st.session_state.kalah = 0
    st.session_state.seri = 0
    st.session_state.riwayat = []
    st.session_state.hasil_terakhir = None


init_state()

st.title("✊✌️✋ Batu Gunting Kertas")
st.caption("Lawan komputer! Pilih salah satu di bawah ini.")

# Tombol pilihan
kolom = st.columns(3)
for col, (nama, emoji) in zip(kolom, PILIHAN.items()):
    if col.button(f"{emoji}\n{nama}", use_container_width=True, key=f"btn_{nama}"):
        main_ronde(nama)

st.divider()

# Hasil ronde terakhir
if st.session_state.hasil_terakhir:
    pemain, komputer, hasil = st.session_state.hasil_terakhir
    c1, c2 = st.columns(2)
    c1.metric("Kamu", f"{PILIHAN[pemain]} {pemain}")
    c2.metric("Komputer", f"{PILIHAN[komputer]} {komputer}")

    if hasil == "menang":
        st.success("🎉 Kamu MENANG!")
    elif hasil == "kalah":
        st.error("😢 Kamu KALAH!")
    else:
        st.info("🤝 Hasil SERI!")
else:
    st.info("Klik salah satu tombol untuk mulai bermain.")

# Papan skor
st.subheader("Papan Skor")
s1, s2, s3 = st.columns(3)
s1.metric("Menang", st.session_state.menang)
s2.metric("Kalah", st.session_state.kalah)
s3.metric("Seri", st.session_state.seri)

# Riwayat
if st.session_state.riwayat:
    with st.expander("Riwayat permainan"):
        for baris in st.session_state.riwayat[:10]:
            st.write(baris)

st.button("🔄 Reset Permainan", on_click=reset_game)

with st.expander("Aturan main"):
    st.write(
        "- Batu mengalahkan Gunting\n"
        "- Gunting mengalahkan Kertas\n"
        "- Kertas mengalahkan Batu\n"
        "- Pilihan sama = Seri"
    )

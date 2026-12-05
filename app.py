import random
import time

import pandas as pd
import streamlit as st

# =============================================================
# 1. KONFIGURASI HALAMAN
# =============================================================
st.set_page_config(
    page_title="Binary Search: Iteratif vs Rekursif",
    layout="wide"
)

st.title("📦 Binary Search: Iteratif vs Rekursif")
st.caption(
    "Studi kasus: mencari pesanan berdasarkan Order_ID "
    "pada dataset Amazon Delivery"
)

st.markdown("""
**Tim Pengembang:**  
• **Muhammad Zehan Royyan Wahyudi** (`103012500281`)  
• **Muhammad Gathan Alghifari** (`103012530014`)  
• **Nahdah Runa Musyaffa** (`103012530054`)
""")


# =============================================================
# 2. LOAD DATA
# =============================================================
@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df = df.dropna(subset=["Order_ID"])
    df = df.sort_values("Order_ID").reset_index(drop=True)
    return df


df = load_data("amazon_delivery_cleaned.csv")
order_ids = df["Order_ID"].tolist()


# =============================================================
# 3. ALGORITMA
# =============================================================
def binary_search_iteratif(arr, target, log=None):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if log is not None:
            log.append((low, mid, high, arr[mid]))

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def binary_search_rekursif(arr, target, low, high, log=None):
    if low > high:
        return -1

    mid = (low + high) // 2

    if log is not None:
        log.append((low, mid, high, arr[mid]))

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_rekursif(
            arr, target, mid + 1, high, log
        )
    else:
        return binary_search_rekursif(
            arr, target, low, mid - 1, log
        )


def ukur_waktu(fungsi, ulang):
    mulai = time.perf_counter()

    for _ in range(ulang):
        fungsi()

    return (time.perf_counter() - mulai) * 1000


# =============================================================
# 4. CALLBACK ACAK ORDER ID
# =============================================================
def acak_order_id():
    if order_ids:
        st.session_state["target"] = random.choice(order_ids)


# =============================================================
# 5. INPUT PENGGUNA
# =============================================================
st.subheader("🔍 Cari Pesanan")

if "target" not in st.session_state:
    st.session_state["target"] = order_ids[0] if order_ids else ""

c1, c2, c3, c4 = st.columns([3, 1, 1, 1])

with c1:
    target = st.text_input(
        "Order_ID",
        key="target"
    )

with c2:
    st.write("")
    st.write("")
    st.button(
        "🎲 Acak",
        use_container_width=True,
        on_click=acak_order_id
    )

with c3:
    n = st.selectbox(
        "Ukuran data (n)",
        [1000, 5000, 10000, 20000, len(order_ids)],
        index=4
    )

with c4:
    ulang = st.number_input(
        "Pengulangan",
        100,
        10000,
        1000,
        step=100
    )

st.caption(
    f"Total data: {len(order_ids):,} pesanan "
    "(sudah diurutkan berdasarkan Order_ID)"
)

jalankan = st.button("Bandingkan", type="primary")


# =============================================================
# 6. PROSES & HASIL
# =============================================================
if jalankan:
    arr = order_ids[:n]
    target = target.strip()

    log_it, log_re = [], []

    idx_it = binary_search_iteratif(arr, target, log_it)

    idx_re = binary_search_rekursif(
        arr, target, 0, len(arr) - 1, log_re
    )

    t_it = ukur_waktu(
        lambda a=arr, t=target: binary_search_iteratif(a, t),
        ulang
    )

    t_re = ukur_waktu(
        lambda a=arr, t=target: binary_search_rekursif(
            a, t, 0, len(a) - 1
        ),
        ulang
    )

    # ---- Detail pesanan ----
    if idx_it != -1:
        st.success(f"Pesanan ditemukan di indeks {idx_it:,}")

        st.dataframe(
            df.iloc[[idx_it]],
            hide_index=True,
            use_container_width=True
        )
    else:
        st.warning(
            f"Order_ID '{target}' tidak ada pada {n:,} data pertama"
        )

    # ---- Dua kartu perbandingan ----
    kiri, kanan = st.columns(2)

    with kiri:
        with st.container(border=True):
            st.markdown("### 🔵 Iteratif")
            st.caption(
                "While-loop · Waktu O(log n) · Memori O(1)"
            )

            m1, m2 = st.columns(2)

            m1.metric(
                f"Waktu ({ulang}x)",
                f"{t_it:.3f} ms"
            )

            m2.metric("Langkah", len(log_it))

            st.dataframe(
                pd.DataFrame(
                    log_it,
                    columns=["low", "mid", "high", "arr[mid]"]
                ),
                hide_index=True,
                use_container_width=True
            )

    with kanan:
        with st.container(border=True):
            st.markdown("### 🟠 Rekursif")
            st.caption(
                "Divide & Conquer · Waktu O(log n) · Memori O(log n)"
            )

            m1, m2 = st.columns(2)

            m1.metric(
                f"Waktu ({ulang}x)",
                f"{t_re:.3f} ms"
            )

            m2.metric("Kedalaman rekursi", len(log_re))

            st.dataframe(
                pd.DataFrame(
                    log_re,
                    columns=["low", "mid", "high", "arr[mid]"]
                ),
                hide_index=True,
                use_container_width=True
            )

    # ---- Kesimpulan singkat ----
    lebih_cepat = "Iteratif" if t_it < t_re else "Rekursif"
    selisih = abs(t_it - t_re)

    st.info(
        f"**{lebih_cepat}** lebih cepat {selisih:.3f} ms "
        f"untuk {ulang} kali pencarian. "
        f"Jumlah langkah keduanya sama ({len(log_it)}), "
        "karena logikanya sama. "
        "Perbedaan waktu berasal dari biaya pemanggilan "
        "fungsi pada rekursif."
    )

    # ---- Grafik waktu terhadap n ----
    st.subheader("📈 Waktu vs Ukuran Data")

    ukuran = [1000, 5000, 10000, 20000, len(order_ids)]
    baris = []

    for u in ukuran:
        sub = order_ids[:u]
        cari = sub[-1]

        baris.append({
            "n": u,
            "Iteratif (ms)": ukur_waktu(
                lambda s=sub, c=cari: binary_search_iteratif(s, c),
                ulang
            ),
            "Rekursif (ms)": ukur_waktu(
                lambda s=sub, c=cari, hi=u - 1:
                    binary_search_rekursif(s, c, 0, hi),
                ulang
            ),
        })

    hasil = pd.DataFrame(baris)

    st.line_chart(
        hasil,
        x="n",
        y=["Iteratif (ms)", "Rekursif (ms)"]
    )

    st.dataframe(
        hasil,
        hide_index=True,
        use_container_width=True
    )

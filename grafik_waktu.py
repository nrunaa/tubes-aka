"""Membuat grafik batang dan garis untuk Bab 3 laporan (Tabel 3.1).

Jalankan:  pip install matplotlib
           python grafik_waktu.py
Hasil: grafik_batang.png dan grafik_garis.png di folder yang sama.
Angka waktu diambil dari kartu Iteratif dan Rekursif pada screenshot aplikasi
(total 1000 kali pencarian, elemen terakhir pada tiap ukuran data).
"""
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

# (n, waktu iteratif ms, waktu rekursif ms)
DATA = [
    (1000, 2.395, 3.045),
    (5000, 2.651, 2.264),
    (10000, 2.049, 2.823),
    (20000, 2.432, 3.357),
    (43739, 2.236, 3.903),
]

BIRU, ORANYE = "#257de0", "#f47230"
TEKS, ABU, GRID = "#191919", "#666666", "#e3e3e3"
ada = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next(
    (f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in ada), "sans-serif")

n = [d[0] for d in DATA]
it = [d[1] for d in DATA]
re_ = [d[2] for d in DATA]


def angka(x, desimal=3):
    """Format Indonesia: titik untuk ribuan, koma untuk desimal."""
    s = f"{x:,.{desimal}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def rapikan(ax):
    for sisi in ("top", "right"):
        ax.spines[sisi].set_visible(False)
    for sisi in ("left", "bottom"):
        ax.spines[sisi].set_color("#b5b5b5")
    ax.tick_params(colors=ABU, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda v, _: angka(v, 0 if v == int(v) else 1)))


# ---- grafik batang ----
fig, ax = plt.subplots(figsize=(6.3, 2.9), dpi=220)
lebar = 0.36
x = range(len(DATA))
b1 = ax.bar([i - lebar / 2 for i in x], it, lebar, color=BIRU,
            edgecolor="white", linewidth=1.2, label="Iteratif")
b2 = ax.bar([i + lebar / 2 for i in x], re_, lebar, color=ORANYE,
            edgecolor="white", linewidth=1.2, label="Rekursif")
atas = max(it + re_)
for batang, nilai in ((b1, it), (b2, re_)):
    for b, v in zip(batang, nilai):
        ax.text(b.get_x() + b.get_width() / 2, v + atas * 0.015, angka(v),
                ha="center", va="bottom", fontsize=7.5, color=TEKS)
ax.set_xticks(list(x))
ax.set_xticklabels([f"n = {angka(v, 0)}" for v in n])
ax.set_ylabel("Waktu total 1000 pencarian (ms)", color=ABU, fontsize=9)
ax.set_xlabel("Ukuran data", color=ABU, fontsize=9)
ax.set_ylim(0, atas * 1.14)
rapikan(ax)
ax.legend(frameon=False, loc="upper left", fontsize=9, ncol=2)
fig.tight_layout()
fig.savefig("grafik_batang.png", facecolor="white")
plt.close(fig)

# ---- grafik garis ----
fig, ax = plt.subplots(figsize=(6.3, 2.9), dpi=220)
ax.plot(n, it, color=BIRU, linewidth=2, marker="o", markersize=6,
        markeredgecolor="white", markeredgewidth=1.2, label="Iteratif")
ax.plot(n, re_, color=ORANYE, linewidth=2, marker="s", markersize=6,
        markeredgecolor="white", markeredgewidth=1.2, label="Rekursif")
ax.annotate(angka(it[-1]), (n[-1], it[-1]), textcoords="offset points",
            xytext=(-4, -13), ha="right", fontsize=8, color=TEKS)
ax.annotate(angka(re_[-1]), (n[-1], re_[-1]), textcoords="offset points",
            xytext=(-4, 8), ha="right", fontsize=8, color=TEKS)
ax.set_xticks(n)
ax.set_xticklabels([angka(v, 0) for v in n])
ax.set_xlim(-1500, max(n) + 2500)
ax.set_ylim(0, max(it + re_) * 1.15)
ax.set_ylabel("Waktu total 1000 pencarian (ms)", color=ABU, fontsize=9)
ax.set_xlabel("Ukuran data (n)", color=ABU, fontsize=9)
rapikan(ax)
ax.legend(frameon=False, loc="upper left", fontsize=9, ncol=2)
fig.tight_layout()
fig.savefig("grafik_garis.png", facecolor="white")
plt.close(fig)
print("Selesai: grafik_batang.png, grafik_garis.png")

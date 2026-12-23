"""Vẽ các hình của báo cáo và lưu thành ảnh PNG."""
import locale
import matplotlib
matplotlib.use("Agg")  # chỉ lưu ảnh, không mở cửa sổ
import matplotlib.pyplot as plt
import numpy as np
from danh_gia import db

try:
    locale.setlocale(locale.LC_NUMERIC, "vi_VN")  # trục số dùng dấu phẩy thập phân
except locale.Error:
    pass
plt.rcParams.update({"savefig.dpi": 220, "font.size": 11, "axes.formatter.use_locale": True,
                     "font.family": ["Times New Roman", "DejaVu Serif"], "axes.grid": True,
                     "grid.alpha": 0.3, "axes.spines.top": False, "axes.spines.right": False})
KIEU = [("#1f5fa8", "-"), ("#c8501e", "--")]  # màu và kiểu nét của hai bộ lọc
XAM = "#555555"

def luu(fig, tep, x_ten, y_ten):
    fig.axes[-1].set_xlabel(x_ten)
    for ax, ten in zip(fig.axes, y_ten if isinstance(y_ten, list) else [y_ten] * len(fig.axes)):
        ax.set_ylabel(ten)
    fig.tight_layout()
    fig.savefig(tep)
    plt.close(fig)

def chu_giai(ax):
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)

def ve_tin_hieu(t, s, cac_x, cac_ten, tep, den_ms):
    """Vẽ từng tín hiệu trong cac_x cùng với tín hiệu sạch s, mỗi tín hiệu một ô."""
    so = len(cac_x)
    fig, axs = plt.subplots(so, 1, figsize=(6.5, 1.4 + 0.8 * so), sharex=True, squeeze=False)
    for ax, x, ten, (mau, _) in zip(axs[:, 0], cac_x, cac_ten, KIEU):
        ax.plot(t * 1000, s, color=XAM, ls="--", lw=1.2, label="Tín hiệu sạch s (12 Hz)")
        ax.plot(t * 1000, x, color=mau, label=ten)
        ax.set_xlim(0, den_ms)
        chu_giai(ax)
    luu(fig, tep, "Thời gian (ms)", "Biên độ")

def ve_pho(cac_x, cac_ten, fs, doan, tep):
    L, so = int(round(doan * fs)), len(cac_x)
    f = np.fft.rfftfreq(L, 1 / fs)
    fig, axs = plt.subplots(so, 1, figsize=(6.5, 0.9 + 0.8 * so), sharex=True, squeeze=False)
    for ax, x, ten, (mau, _) in zip(axs[:, 0], cac_x, cac_ten, KIEU):
        a = db(2 * np.abs(np.fft.rfft(x[-L:])) / L + 1e-12)
        ax.vlines(f, -100, np.maximum(a, -100), color=mau, lw=2.5)
        for fk, ak in zip(f, a):
            if ak > -97:
                chu = f"{fk:g} Hz: {ak:.1f} dB".replace(".", ",").replace("-", "−")
                ax.annotate(chu, (fk, ak), xytext=(5, -2), textcoords="offset points", va="center")
        ax.set(xlim=(0, 50), ylim=(-100, 12), yticks=[0, -50, -100])
        ax.set_title(ten, fontsize=11, loc="left", pad=2)
    luu(fig, tep, "Tần số (Hz)", "Biên độ (dB)")

def ve_he_so(cac_h, cac_ten, tep):
    fig, axs = plt.subplots(1, 2, figsize=(6.5, 2.2), sharey=True)
    for ax, h, ten, (mau, _) in zip(axs, cac_h, cac_ten, KIEU):
        tam = (len(h) - 1) // 2
        ax.vlines(np.arange(len(h)), 0, h, color=mau, lw=1)
        ax.axvline(tam, color=XAM, ls=":")
        ax.annotate(f"tâm n = {tam}", (tam, max(h)), xytext=(8, -5), textcoords="offset points")
        ax.set_title(ten, fontsize=11)
        ax.set_xlabel("n (mẫu)")
    luu(fig, tep, "n (mẫu)", ["Hệ số h[n]", ""])

def ve_dap_ung(f, cac_H, cac_ten, tep, vach=(), f_max=60):
    fig, ax = plt.subplots(figsize=(6.5, 2.7))
    for H, ten, (mau, net) in zip(cac_H, cac_ten, KIEU):
        ax.plot(f, db(np.abs(H) + 1e-12), color=mau, ls=net, label=ten)
    for v in vach:
        ax.axvline(v, color=XAM, ls=":")
        ax.annotate(f"{v:g} Hz", (v, -97), xytext=(-3, 0), textcoords="offset points", ha="right")
    ax.set(xlim=(0, f_max), ylim=(-100, 5))
    chu_giai(ax)
    luu(fig, tep, "Tần số (Hz)", "Độ lợi (dB)")

def ve_dap_ung_buoc(fs, cac_y, cac_ten, tep):
    fig, ax = plt.subplots(figsize=(6.5, 2.6))
    for y, ten, (mau, net) in zip(cac_y, cac_ten, KIEU):
        t = (np.arange(len(y)) - 100) * 1000 / fs
        tre = t[np.argmax(y >= 0.5)]
        ax.plot(t, y, color=mau, ls=net, label=ten)
        ax.plot(tre, 0.5, "o", color=mau)
        ax.annotate(f"{tre:g} ms", (tre, 0.5), xytext=(7, -12), textcoords="offset points")
    ax.axhline(0.5, color=XAM, ls=":")
    ax.set_xlim(-20, 350)
    chu_giai(ax)
    luu(fig, tep, "Thời gian tính từ lúc có bước nhảy (ms)", "Đầu ra")

def ve_quet_N(quet, tep):
    N, g1, g2, tre = quet
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 3.7), sharex=True, height_ratios=[3, 2])
    ax1.plot(N, g1, "s-", color="#3c8d4f", label="Tại 12 Hz (hữu ích)")
    ax1.plot(N, g2, "o-", color=KIEU[1][0], label="Tại 30 Hz (nhiễu)")
    ax1.legend(loc="center right", frameon=False)
    ax2.plot(N, tre, "^-", color=KIEU[0][0])
    luu(fig, tep, "Số hệ số N", ["Độ lợi (dB)", "Độ trễ (ms)"])

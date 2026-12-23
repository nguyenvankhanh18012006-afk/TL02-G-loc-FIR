# TL02-G: so sánh hai bộ lọc FIR thông thấp cùng tần số cắt nhưng khác bậc.
# Cách dùng: chép toàn bộ tệp này, dán vào Python rồi chạy. Không cần tệp nào khác.
# Cần hai thư viện: pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt

# ===== Tham số: đổi ở đây rồi chạy lại =====
FS = 1000             # tần số lấy mẫu (Hz)
T = 2.0               # độ dài tín hiệu (s)
F1, A1 = 12, 1.0      # tín hiệu hữu ích: tần số (Hz), biên độ
F2, A2 = 30, 0.5      # nhiễu: tần số (Hz), biên độ
FC = 20               # tần số cắt chung (Hz)
CAC_N = [101, 301]    # số hệ số của các bộ lọc (số lẻ)

# ===== Các hàm chính, giống hệt trong thư mục python =====
def thiet_ke_fir(N, fc, fs):
    """Trả về N hệ số h[n] của bộ lọc có tần số cắt fc (Hz), tần số lấy mẫu fs (Hz)."""
    if N % 2 == 0:
        raise ValueError("N phải là số lẻ để độ trễ (N-1)/2 là số nguyên mẫu")
    if not 0 < fc < fs / 2:
        raise ValueError("Tần số cắt phải nằm trong (0, fs/2)")
    n = np.arange(N)
    M = (N - 1) / 2                                        # vị trí tâm
    h_lt = (2 * fc / fs) * np.sinc(2 * fc / fs * (n - M))  # công thức (2.3)
    w = 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1))      # cửa sổ Hamming (2.4)
    h = h_lt * w
    return h / np.sum(h)                                   # chuẩn hoá (2.5)

def loc_fir(x, h):
    """Tích chập (2.2), giữ len(x) mẫu đầu: y[n] chỉ dùng mẫu hiện tại và mẫu quá khứ."""
    return np.convolve(x, h)[:len(x)]

def db(ti_so):
    """Đổi tỉ số biên độ sang decibel (2.1)."""
    return 20 * np.log10(np.abs(ti_so))

def bien_do_tai_tan_so(x, f, fs, doan):
    """Biên độ thành phần tần số f, đo bằng FFT trên đoạn cuối dài doan giây (2.9)."""
    L = int(round(doan * fs))
    X = np.fft.rfft(x[-L:])
    return 2 * abs(X[int(round(f * L / fs))]) / L

def do_tre_buoc(ham_loc, fs, n_bat_dau=100, so_mau=1000):
    """Độ trễ (ms): đưa vào bước nhảy 0 -> 1, tìm mẫu đầu tiên có đầu ra >= 0,5."""
    u = np.zeros(so_mau)
    u[n_bat_dau:] = 1.0
    y = ham_loc(u)
    n50 = int(np.argmax(y >= 0.5))
    return (n50 - n_bat_dau) * 1000 / fs

def rmse_sau_bu_tre(y, s, tre_mau, L):
    """RMSE (2.10) trên L mẫu cuối, sau khi dịch tín hiệu sạch s đi tre_mau mẫu."""
    het = len(s) - int(round(tre_mau))
    return np.sqrt(np.mean((y[-L:] - s[het - L:het]) ** 2))

# ===== Sinh tín hiệu, lọc và đo =====
t = np.arange(int(round(FS * T))) / FS
s = A1 * np.sin(2 * np.pi * F1 * t)
x = s + A2 * np.sin(2 * np.pi * F2 * t)
cac_y = []
print("  N  12 Hz (dB)  30 Hz (dB)  Tre (ms)    RMSE")
for N in CAC_N:
    h = thiet_ke_fir(N, FC, FS)
    y = loc_fir(x, h)
    g1 = db(bien_do_tai_tan_so(y, F1, FS, 1.0) / bien_do_tai_tan_so(x, F1, FS, 1.0))
    g2 = db(bien_do_tai_tan_so(y, F2, FS, 1.0) / bien_do_tai_tan_so(x, F2, FS, 1.0))
    tre = do_tre_buoc(lambda u: loc_fir(u, h), FS)
    rmse = rmse_sau_bu_tre(y, s, tre * FS / 1000, FS)
    print(f"{N:3d}{g1:12.2f}{g2:12.2f}{tre:10.1f}{rmse:8.4f}")
    cac_y.append(y)

# ===== Vẽ tín hiệu vào và các đầu ra =====
fig, axs = plt.subplots(len(CAC_N) + 1, 1, figsize=(8, 6), sharex=True)
for ax, v, ten in zip(axs, [x] + cac_y, ["Tín hiệu vào"] + [f"Sau lọc, N = {N}" for N in CAC_N]):
    ax.plot(t * 1000, s, "--", color="gray", label="Tín hiệu sạch")
    ax.plot(t * 1000, v, label=ten)
    ax.legend(loc="upper right")
    ax.grid(alpha=0.3)

axs[-1].set_xlim(0, 600)
axs[-1].set_xlabel("Thời gian (ms)")
plt.tight_layout()
plt.show()

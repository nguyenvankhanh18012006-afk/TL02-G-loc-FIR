"""Các chỉ số đánh giá: biên độ tại một tần số, độ trễ, RMSE, dải chuyển tiếp."""
import numpy as np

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

def dai_chuyen_tiep(ham_H, f_max=60.0, buoc=0.01):
    """Hai tần số (Hz) mà biên độ bắt đầu xuống dưới 99 % và dưới 1 %."""
    f = np.arange(0, f_max, buoc)
    a = np.abs(ham_H(f))
    return f[np.argmax(a < 0.99)], f[np.argmax(a < 0.01)]

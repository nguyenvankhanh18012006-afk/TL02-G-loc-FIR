"""Bộ lọc FIR thông thấp: thiết kế bằng cửa sổ Hamming, lọc, tính đáp ứng tần số."""
import numpy as np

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

def dap_ung_tan_so(h, f, fs):
    """Đáp ứng tần số H(f) theo (2.8) tại các tần số f (Hz)."""
    n = np.arange(len(h))
    return np.exp(-2j * np.pi * np.outer(f, n) / fs) @ h

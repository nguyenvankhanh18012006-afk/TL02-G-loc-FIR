"""Sinh tín hiệu 12 Hz cộng nhiễu 30 Hz và ghi ra data/tin_hieu_vao.csv."""
import sys
from pathlib import Path
import numpy as np
import tham_so as ts

sys.stdout.reconfigure(encoding="utf-8")  # in được tiếng Việt trên Windows
TEP_VAO = Path(__file__).parent / "data" / "tin_hieu_vao.csv"

def sinh_tin_hieu(fs=ts.FS, T=ts.THOI_GIAN, f1=ts.F_HUU_ICH, a1=ts.A_HUU_ICH,
                  f2=ts.F_NHIEU, a2=ts.A_NHIEU, sigma=0.0):
    """Trả về thời gian t, tín hiệu sạch s, tín hiệu vào x. sigma > 0: thêm nhiễu trắng."""
    t = np.arange(int(round(fs * T))) / fs
    s = a1 * np.sin(2 * np.pi * f1 * t)
    x = s + a2 * np.sin(2 * np.pi * f2 * t)
    if sigma > 0:
        x = x + np.random.default_rng(2026).normal(0.0, sigma, len(t))
    return t, s, x

def luu_csv(t, s, x):
    TEP_VAO.parent.mkdir(exist_ok=True)
    np.savetxt(TEP_VAO, np.c_[t, s, x], fmt="%.6f", delimiter=",",
               header="t_s,s_sach,x_vao", comments="")

def doc_csv():
    return np.loadtxt(TEP_VAO, delimiter=",", skiprows=1).T

if __name__ == "__main__":
    t, s, x = sinh_tin_hieu()
    luu_csv(t, s, x)
    print(f"Đã ghi {len(t)} mẫu ({ts.THOI_GIAN} s, {ts.FS} Hz) vào data/{TEP_VAO.name}")

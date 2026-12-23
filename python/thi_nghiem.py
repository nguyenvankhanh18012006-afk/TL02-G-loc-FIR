"""Thí nghiệm bổ sung TN0 - TN3. Dùng tham số cố định, không phụ thuộc tham_so.py."""
import numpy as np
import ve_do_thi as vd
from bo_loc import dap_ung_tan_so, thiet_ke_fir
from danh_gia import dai_chuyen_tiep, db
from main import KQ, danh_gia_bo_loc, ghi_csv
from sinh_du_lieu import sinh_tin_hieu

FS, FC = 1000, 20.0

def tn0():
    print("TN0. Búp phụ cao nhất khi cắt cụt và khi nhân cửa sổ Hamming (fc = 20 Hz)")
    f = np.arange(0, 200, 0.02)
    for N in (101, 301):
        h_cat = np.sinc(2 * FC / FS * (np.arange(N) - (N - 1) / 2))
        cac_H = [dap_ung_tan_so(h, f, FS) for h in (h_cat / np.sum(h_cat), thiet_ke_fir(N, FC, FS))]
        for ten, H in zip(("cắt cụt", "Hamming"), cac_H):
            a = np.abs(H)
            dinh = (a[1:-1] > a[:-2]) & (a[1:-1] >= a[2:]) & (f[1:-1] > FC)  # các đỉnh sau fc
            print(f"  N = {N}, {ten}: búp phụ {db(a[1:-1][dinh].max()):.1f} dB, "
                  f"tại fc {db(a[int(FC / 0.02)]):.2f} dB")
        if N == 101:
            vd.ve_dap_ung(f, cac_H[::-1], ["Cửa sổ Hamming", "Cắt cụt (cửa sổ chữ nhật)"],
                          KQ / "hinh9_cua_so.png", f_max=120)

def tn1():
    print("\nTN1. Dải chuyển tiếp 99 % - 1 %\n  fs    N    f99    f01     BW  4fs/(N-1)     k")
    hang = []
    for fs, N in [(1000, N) for N in (101, 151, 201, 251, 301, 401)] + [(500, 101)]:
        h = thiet_ke_fir(N, FC, fs)
        f99, f01 = dai_chuyen_tiep(lambda f: dap_ung_tan_so(h, f, fs))
        bw = f01 - f99
        so = [f"{v:.2f}" for v in (f99, f01, bw, 4 * fs / (N - 1), bw * (N - 1) / fs)]
        print(f"{fs:>4}{N:>5}{so[0]:>7}{so[1]:>7}{so[2]:>7}{so[3]:>11}{so[4]:>6}")
        hang.append([fs, N] + so)
    ghi_csv("dai_chuyen_tiep.csv",
            ["fs_Hz", "N", "f99_Hz", "f01_Hz", "BW_do_Hz", "BW_cong_thuc_Hz", "k_do"], hang)

def tn2():
    for N in range(3, 402, 2):
        a1, a2 = np.abs(dap_ung_tan_so(thiet_ke_fir(N, FC, FS), [12.0, 30.0], FS))
        if a1 >= 0.99 and a2 <= 0.01:
            print(f"\nTN2. N nhỏ nhất để tách hẳn 12 Hz và 30 Hz: N = {N}, 12 Hz còn {a1:.2%}, "
                  f"30 Hz {db(a2):.2f} dB, trễ {(N - 1) / 2:.0f} ms")
            return

def tn3():
    print("\nTN3. Đổi một tham số mỗi lần: N, 12 Hz (dB), 30 Hz (dB), trễ (ms), RMSE")
    hang = []
    for ten, fc, fs, a2, sigma in (("Gốc", FC, FS, 0.5, 0), ("fc = 25 Hz", 25.0, FS, 0.5, 0),
                                   ("Biên độ nhiễu 1.0", FC, FS, 1.0, 0),
                                   ("Nhiễu trắng sigma = 0.2", FC, FS, 0.5, 0.2),
                                   ("fs = 500 Hz", FC, 500, 0.5, 0)):
        t, s, x = sinh_tin_hieu(fs, 2.0, 12.0, 1.0, 30.0, a2, sigma)
        for N in (101, 301):
            g1, g2, tre, e, _ = danh_gia_bo_loc(thiet_ke_fir(N, fc, fs), x, s, fs, 12.0, 30.0, 1.0)
            print(f"  {ten:<24}{N:>4}{g1:>8.2f}{g2:>8.2f}{tre:>7.1f}{e:>9.4f}")
            hang.append([ten, N, f"{g1:.3f}", f"{g2:.3f}", f"{tre:.1f}", f"{e:.4f}"])
    ghi_csv("doi_tham_so.csv",
            ["cau_hinh", "N", "do_loi_12Hz_dB", "do_loi_30Hz_dB", "tre_ms", "rmse_sau_loc"], hang)

if __name__ == "__main__":
    tn0(); tn1(); tn2(); tn3()

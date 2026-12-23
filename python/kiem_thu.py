"""Hai ca kiểm thử. Dùng tham số cố định, không phụ thuộc tham_so.py."""
import numpy as np
from bo_loc import dap_ung_tan_so, loc_fir, thiet_ke_fir
from danh_gia import bien_do_tai_tan_so, db, do_tre_buoc
from main import danh_gia_bo_loc
from sinh_du_lieu import sinh_tin_hieu

FS, FC = 1000, 20.0
ket_qua = []

def kiem_tra(ten, dat, chi_tiet=""):
    ket_qua.append(bool(dat))
    print(f"  [{'ĐẠT' if dat else 'KHÔNG ĐẠT'}] {ten}" + (f": {chi_tiet}" if chi_tiet else ""))

def kt1():
    print("KT1. Chức năng cơ bản (N = 101, fc = 20 Hz, fs = 1000 Hz)")
    h = thiet_ke_fir(101, FC, FS)
    kiem_tra("Bộ lọc có đúng N hệ số", len(h) == 101, f"{len(h)}")
    kiem_tra("Hệ số đối xứng h[n] = h[N-1-n]", np.allclose(h, h[::-1]))
    kiem_tra("Tổng hệ số bằng 1", abs(np.sum(h) - 1) < 1e-9, f"{np.sum(h):.12f}")
    xung = np.zeros(500)
    xung[0] = 1.0
    y = loc_fir(xung, h)
    kiem_tra("Lọc giữ nguyên độ dài tín hiệu", len(y) == 500, f"{len(y)} mẫu")
    kiem_tra("Đáp ứng xung trùng với dãy h", np.allclose(y[:101], h) and np.allclose(y[101:], 0))
    H0 = abs(dap_ung_tan_so(h, 0.0, FS)[0])
    kiem_tra("Đáp ứng tần số tại 0 Hz bằng 1", abs(H0 - 1) < 1e-9, f"{H0:.6f}")
    a = bien_do_tai_tan_so(0.7 * np.sin(2 * np.pi * 12 * np.arange(2000) / FS), 12, FS, 1.0)
    kiem_tra("Đo đúng biên độ 0,7 của một sin 12 Hz", abs(a - 0.7) < 1e-6, f"{a:.6f}")
    tre = do_tre_buoc(lambda u: loc_fir(u, h), FS)
    kiem_tra("Độ trễ bằng (N-1)/2 mẫu = 50 ms", abs(tre - 50) < 1e-9, f"{tre:.1f} ms")

def kt2():
    print("\nKT2. Theo mã TL02-G: 12 Hz + nhiễu 30 Hz, N = 101 và N = 301, cùng fc = 20 Hz")
    t, s, x = sinh_tin_hieu(FS, 2.0, 12.0, 1.0, 30.0, 0.5)
    do = {}
    for N in (101, 301):
        h = thiet_ke_fir(N, FC, FS)
        g1, g2, tre = do[N] = danh_gia_bo_loc(h, x, s, FS, 12.0, 30.0, 1.0)[:3]
        lech = np.max(np.abs(db(dap_ung_tan_so(h, [12.0, 30.0], FS)) - [g1, g2]))
        kiem_tra(f"N = {N}: số đo khớp lý thuyết, lệch < 0,1 dB", lech < 0.1, f"{lech:.4f} dB")
        kiem_tra(f"N = {N}: nhiễu 30 Hz giảm ít nhất 20 dB", g2 <= -20, f"{g2:.2f} dB")
        kiem_tra(f"N = {N}: tín hiệu 12 Hz giữ trong ±1,5 dB", abs(g1) <= 1.5, f"{g1:+.2f} dB")
        kiem_tra(f"N = {N}: trễ bằng (N-1)/2 mẫu", abs(tre - (N - 1) / 2) < 1e-9, f"{tre:.1f} ms")
    chenh, ti_le = do[301][1] - do[101][1], do[301][2] / do[101][2]
    kiem_tra("Bậc cao giảm nhiễu sâu hơn ít nhất 20 dB", chenh <= -20, f"{chenh:.2f} dB")
    kiem_tra("Bậc cao trễ gấp 3 lần bậc thấp", abs(ti_le - 3) < 1e-9, f"{ti_le:.2f} lần")

if __name__ == "__main__":
    kt1()
    kt2()
    print(f"\nTổng: {sum(ket_qua)}/{len(ket_qua)} mục đạt.")

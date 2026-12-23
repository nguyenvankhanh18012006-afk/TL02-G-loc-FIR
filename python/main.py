"""Chương trình chính: so sánh hai bộ lọc FIR cùng tần số cắt nhưng khác bậc."""
import csv
from pathlib import Path
import numpy as np
import tham_so as ts
import ve_do_thi as vd
from bo_loc import dap_ung_tan_so, loc_fir, thiet_ke_fir
from danh_gia import bien_do_tai_tan_so, db, do_tre_buoc, rmse_sau_bu_tre
from sinh_du_lieu import doc_csv, luu_csv, sinh_tin_hieu

KQ = Path(__file__).parent / "ket_qua"
KQ.mkdir(exist_ok=True)

def ghi_csv(ten_tep, tieu_de, cac_hang):
    with open(KQ / ten_tep, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([tieu_de] + cac_hang)

def danh_gia_bo_loc(h, x, s, fs, f1, f2, doan):
    """Lọc x rồi đo: độ lợi (dB) tại f1 và f2, độ trễ (ms), RMSE. Trả về các số đo và đầu ra y."""
    y = loc_fir(x, h)
    g1, g2 = [db(bien_do_tai_tan_so(y, f, fs, doan) / bien_do_tai_tan_so(x, f, fs, doan))
              for f in (f1, f2)]
    tre = do_tre_buoc(lambda u: loc_fir(u, h), fs)
    return g1, g2, tre, rmse_sau_bu_tre(y, s, tre * fs / 1000, int(doan * fs)), y

def chay():
    fs, f_do = ts.FS, [ts.F_HUU_ICH, ts.F_NHIEU]
    if ts.THOI_GIAN - ts.DOAN_DO < (max(ts.N_QUET + [ts.N_CAO]) - 1) / fs:
        print("CẢNH BÁO: tín hiệu quá ngắn, đoạn đo còn nằm trong giai đoạn quá độ.")
    # 1. Sinh dữ liệu, ghi ra tệp CSV rồi đọc lại
    luu_csv(*sinh_tin_hieu())
    t, s, x = doc_csv()
    rmse_truoc = rmse_sau_bu_tre(x, s, 0, int(ts.DOAN_DO * fs))
    print(f"Đọc {len(x)} mẫu. RMSE trước khi lọc: {rmse_truoc:.4f}\n")
    # 2. Thiết kế, lọc và đo từng bộ lọc
    cac_h, cac_y, cac_ten, hang = [], [], [], []
    print("  N   12 Hz đo  12 Hz LT  30 Hz đo  30 Hz LT  Trễ đo  Trễ LT  RMSE sau lọc")
    for N in (ts.N_THAP, ts.N_CAO):
        h = thiet_ke_fir(N, ts.FC, fs)
        g1, g2, tre, e, y = danh_gia_bo_loc(h, x, s, fs, *f_do, ts.DOAN_DO)
        lt1, lt2 = db(dap_ung_tan_so(h, f_do, fs))
        tre_lt = (N - 1) / 2 * 1000 / fs
        print(f"{N:>3}{g1:>9.2f}{lt1:>10.2f}{g2:>10.2f}{lt2:>10.2f}"
              f"{tre:>9.1f}{tre_lt:>8.1f}{e:>11.4f}")
        hang.append([N] + [f"{v:.4f}" for v in (g1, lt1, g2, lt2, tre, tre_lt, rmse_truoc, e)])
        np.savetxt(KQ / f"he_so_{N}.csv", h)
        cac_h.append(h); cac_y.append(y); cac_ten.append(f"FIR N = {N} (bậc {N - 1})")
    print("(Độ lợi tính bằng dB, độ trễ bằng ms; LT: lý thuyết)")
    ghi_csv("bang_so_sanh.csv",
            ["N", "do_loi_12Hz_do_dB", "do_loi_12Hz_lt_dB", "do_loi_30Hz_do_dB",
             "do_loi_30Hz_lt_dB", "tre_do_ms", "tre_lt_ms", "rmse_truoc_loc", "rmse_sau_loc"], hang)
    # 3. Khảo sát theo số hệ số N
    print("\n  N  12 Hz (dB)  30 Hz (dB)  Trễ (ms)")
    quet = []
    for N in ts.N_QUET:
        h = thiet_ke_fir(N, ts.FC, fs)
        g1, g2 = db(dap_ung_tan_so(h, f_do, fs))
        tre = do_tre_buoc(lambda u: loc_fir(u, h), fs)
        print(f"{N:>3}{g1:>12.2f}{g2:>12.2f}{tre:>10.1f}")
        quet.append([N, f"{g1:.3f}", f"{g2:.3f}", f"{tre:.1f}"])
    ghi_csv("quet_N.csv", ["N", "do_loi_12Hz_dB", "do_loi_30Hz_dB", "tre_ms"], quet)
    # 4. Vẽ hình
    f = np.linspace(0, 60, 1201)
    buoc = np.r_[np.zeros(100), np.ones(600)]
    vd.ve_tin_hieu(t, s, [x], ["Tín hiệu vào x (12 Hz + 30 Hz)"], KQ / "hinh1_tin_hieu_vao.png", 500)
    vd.ve_pho([x], ["Tín hiệu vào"], fs, ts.DOAN_DO, KQ / "hinh2_pho_vao.png")
    vd.ve_he_so(cac_h, cac_ten, KQ / "hinh3_he_so.png")
    vd.ve_dap_ung(f, [dap_ung_tan_so(h, f, fs) for h in cac_h], cac_ten,
                  KQ / "hinh4_dap_ung_bien_do.png", f_do + [ts.FC])
    vd.ve_tin_hieu(t, s, cac_y, ["Đầu ra " + v for v in cac_ten], KQ / "hinh5_tin_hieu_ra.png", 600)
    vd.ve_pho(cac_y, cac_ten, fs, ts.DOAN_DO, KQ / "hinh6_pho_ra.png")
    vd.ve_dap_ung_buoc(fs, [loc_fir(buoc, h) for h in cac_h], cac_ten,
                       KQ / "hinh7_dap_ung_buoc.png")
    vd.ve_quet_N(np.array(quet, dtype=float).T, KQ / "hinh8_quet_N.png")
    print("\nĐã lưu các bảng CSV và 8 hình vào thư mục ket_qua")

if __name__ == "__main__":
    chay()

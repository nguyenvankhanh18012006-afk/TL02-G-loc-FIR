"""Vẽ ba sơ đồ của Chương 3 và lưu vào thư mục ket_qua:
Hình 3.1 (sơ đồ khối), Hình 3.2 (lưu đồ main.py), Hình 3.3 (lưu đồ hàm do_tre_buoc)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # chỉ lưu ảnh, không mở cửa sổ
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

plt.rcParams.update({"font.family": ["Times New Roman", "DejaVu Serif"], "font.size": 11,
                     "savefig.dpi": 220})
NHAT, TEP, NET = "#eaf1f9", "#f6f0e2", "#333333"  # màu ô xử lý, ô tệp, màu nét
OUT = Path(__file__).parent / "ket_qua"
OUT.mkdir(exist_ok=True)


def khung(w, h):
    """Tạo hình rộng w, cao h (inch); toạ độ vẽ tính bằng inch."""
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def o(ax, x, y, w, h, chu, kieu="xuly", dam=None, co=11):
    """Vẽ một ô có tâm (x, y), rộng w, cao h. kieu: dau (bắt đầu, kết thúc), re (rẽ nhánh),
    vaora (vào ra), tep (tệp), xuly (xử lý). dam: dòng chữ đậm phía trên, nếu có."""
    if kieu == "dau":
        ax.add_patch(FancyBboxPatch((x - w/2 + h/2, y - h/2), w - h, h, boxstyle=f"round,pad=0,rounding_size={h/2*0.98}", fc="#dfe7ef", ec=NET, lw=1.1))
        ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle=f"round,pad=0,rounding_size={h/2*0.98}", fc="#dfe7ef", ec=NET, lw=1.1))
    elif kieu == "re":
        ax.add_patch(Polygon([(x - w/2, y), (x, y + h/2), (x + w/2, y), (x, y - h/2)], fc="white", ec=NET, lw=1.1))
    elif kieu == "vaora":
        d = 0.16
        ax.add_patch(Polygon([(x - w/2 + d, y + h/2), (x + w/2 + d/2, y + h/2), (x + w/2 - d, y - h/2), (x - w/2 - d/2, y - h/2)], fc=TEP, ec=NET, lw=1.1))
    else:
        ax.add_patch(Rectangle((x - w/2, y - h/2), w, h, fc=TEP if kieu == "tep" else NHAT, ec=NET, lw=1.1))
    if dam:
        ax.text(x, y + h*0.2, dam, ha="center", va="center", fontsize=co, fontweight="bold")
        ax.text(x, y - h*0.2, chu, ha="center", va="center", fontsize=co - 1)
    else:
        ax.text(x, y, chu, ha="center", va="center", fontsize=co, linespacing=1.15)


def ten(ax, diem, chu=None, vt=None):
    """Vẽ mũi tên đi qua các điểm trong diem; chu: nhãn đặt tại vị trí vt."""
    for a, b in zip(diem[:-2], diem[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=NET, lw=1.2, solid_capstyle="butt")
    ax.annotate("", xy=diem[-1], xytext=diem[-2], arrowprops=dict(arrowstyle="-|>", color=NET, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=12))
    if chu:
        ax.text(*vt, chu, fontsize=10, ha="center", va="center")


# ---------- Hình 3.1: sơ đồ khối ----------
fig, ax = khung(6.5, 4.35)
o(ax, 3.25, 4.05, 2.3, 0.5, "tham số chung", dam="tham_so.py")
o(ax, 1.15, 3.0, 1.95, 0.56, "sinh tín hiệu", dam="sinh_du_lieu.py")
o(ax, 1.15, 1.85, 1.95, 0.56, "t, s, x", "tep", dam="tin_hieu_vao.csv")
o(ax, 3.25, 1.85, 1.6, 0.56, "điều phối", dam="main.py")
o(ax, 5.4, 2.75, 1.85, 0.56, "thiết kế, lọc", dam="bo_loc.py")
o(ax, 5.4, 1.85, 1.85, 0.56, "đo chỉ số", dam="danh_gia.py")
o(ax, 5.4, 0.95, 1.85, 0.56, "vẽ hình", dam="ve_do_thi.py")
o(ax, 3.25, 0.32, 1.95, 0.52, "bảng CSV, ảnh PNG", "tep", dam="ket_qua/")
o(ax, 1.15, 0.72, 1.95, 0.72, "kiem_thu.py, thi_nghiem.py\n(dùng lại hàm lọc và đo);\ndoi_chieu.sce (Scilab)", "xuly", co=10)
ten(ax, [(2.1, 4.05), (1.15, 4.05), (1.15, 3.28)])
ten(ax, [(3.25, 3.8), (3.25, 2.13)])
ten(ax, [(1.15, 2.72), (1.15, 2.13)])
ten(ax, [(2.125, 1.85), (2.45, 1.85)])
for y in (2.75, 0.95):
    ax.plot([4.2, 4.2], [1.85, y], color=NET, lw=1.2)
    ten(ax, [(4.2, y), (4.475, y)])
ten(ax, [(4.05, 1.85), (4.475, 1.85)])
ten(ax, [(5.4, 0.67), (5.4, 0.32), (4.225, 0.32)])
ten(ax, [(3.25, 1.57), (3.25, 0.58)])
fig.savefig(f"{OUT}/so_do_khoi.png"); plt.close(fig)

# ---------- Hình 3.2: lưu đồ main.py ----------
fig, ax = khung(6.5, 5.55)
L, R = 1.72, 4.9
cot1 = [("dau", "Bắt đầu", 0.36), ("xuly", "Đọc tham số, kiểm tra\nđộ dài tín hiệu", 0.56),
        ("xuly", "Sinh t, s, x; ghi tệp CSV\nrồi đọc lại", 0.56), ("xuly", "Thiết kế bộ lọc FIR tiếp theo\n(N = 101, rồi N = 301), cắt 20 Hz", 0.56),
        ("xuly", "Lọc x bằng bộ lọc vừa thiết kế", 0.42), ("xuly", "Đo dB tại 12 Hz và 30 Hz,\nđộ trễ, RMSE", 0.56)]
y = 5.45; tam = []
for k, c, h in cot1:
    o(ax, L, y - h/2, 2.0 if k == "dau" else 2.95, h, c, k); tam.append((y - h/2, h)); y -= h + 0.26
for (a, ha), (b, hb) in zip(tam, tam[1:]):
    ten(ax, [(L, a - ha/2), (L, b + hb/2)])
o(ax, L, 0.5, 2.5, 0.72, "Còn bộ lọc?", "re")
ten(ax, [(L, tam[-1][0] - tam[-1][1]/2), (L, 0.86)])
yl = tam[3][0]
ten(ax, [(L - 1.25, 0.5), (0.1, 0.5), (0.1, yl), (L - 1.475, yl)], "Có", (0.3, 0.62))
cot2 = [("xuly", "Ghi bang_so_sanh.csv", 0.46), ("xuly", "Quét N từ 21 đến 401,\nghi quet_N.csv", 0.6), ("xuly", "Vẽ 8 hình, lưu PNG", 0.46), ("dau", "Kết thúc", 0.36)]
y = 4.35; t2 = []
for k, c, h in cot2:
    o(ax, R, y - h/2, 2.0 if k == "dau" else 2.6, h, c, k); t2.append((y - h/2, h)); y -= h + 0.42
for (a, ha), (b, hb) in zip(t2, t2[1:]):
    ten(ax, [(R, a - ha/2), (R, b + hb/2)])
ten(ax, [(L + 1.25, 0.5), (3.4, 0.5), (3.4, 4.75), (R, 4.75), (R, 4.35)], "Không", (3.14, 0.64))
fig.savefig(f"{OUT}/luu_do_main.png"); plt.close(fig)

# ---------- Hình 3.3: lưu đồ do_tre_buoc ----------
fig, ax = khung(6.5, 2.75)
W = 1.95
o(ax, 1.1, 2.4, 1.5, 0.36, "Bắt đầu", "dau")
o(ax, 1.1, 1.55, W, 0.72, "Tạo bước nhảy u:\n0 trước mẫu 100,\n1 từ mẫu 100", co=10.5)
o(ax, 3.3, 1.55, W, 0.72, "Lọc: y = ham_loc(u)\nĐặt n = 0")
o(ax, 5.45, 1.55, 1.75, 0.82, "y[n] ≥ 0,5?", "re")
o(ax, 5.45, 2.46, 1.3, 0.36, "n = n + 1")
o(ax, 5.45, 0.5, 1.9, 0.62, "n₅₀ = n\ntrễ = (n₅₀ − 100)/fs")
o(ax, 3.3, 0.5, 1.75, 0.5, "Trả về trễ (ms)", "vaora")
o(ax, 1.1, 0.5, 1.5, 0.36, "Kết thúc", "dau")
ten(ax, [(1.1, 2.22), (1.1, 1.91)])
ten(ax, [(1.1 + W/2, 1.55), (3.3 - W/2, 1.55)])
ten(ax, [(3.3 + W/2, 1.55), (5.45 - 0.875, 1.55)])
ten(ax, [(5.45, 1.96), (5.45, 2.28)], "Sai", (5.68, 2.12))
ten(ax, [(4.8, 2.46), (4.42, 2.46), (4.42, 1.55)])
ten(ax, [(5.45, 1.14), (5.45, 0.81)], "Đúng", (5.75, 0.99))
ten(ax, [(4.5, 0.5), (4.2, 0.5)])
ten(ax, [(2.4, 0.5), (1.85, 0.5)])
fig.savefig(f"{OUT}/luu_do_tre.png"); plt.close(fig)

"""Tham số của chương trình. Muốn đổi một tham số: sửa ở đây rồi chạy lại main.py."""
FS = 1000           # tần số lấy mẫu (Hz)
THOI_GIAN = 2.0     # độ dài tín hiệu (s)
F_HUU_ICH = 12.0    # tần số tín hiệu hữu ích (Hz)
A_HUU_ICH = 1.0     # biên độ tín hiệu hữu ích
F_NHIEU = 30.0      # tần số nhiễu (Hz)
A_NHIEU = 0.5       # biên độ nhiễu
FC = 20.0           # tần số cắt chung của hai bộ lọc (Hz)
N_THAP = 101        # số hệ số của bộ lọc bậc thấp (số lẻ)
N_CAO = 301         # số hệ số của bộ lọc bậc cao (số lẻ)
N_QUET = [21, 41, 61, 81, 101, 151, 185, 187, 201, 251, 301, 401]  # các giá trị N khảo sát
DOAN_DO = 1.0       # đo biên độ trên 1 s cuối: chứa đúng 12 chu kỳ và 30 chu kỳ

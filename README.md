# TL02-G: So sánh hai bộ lọc FIR thông thấp cùng tần số cắt nhưng khác bậc

Mã nguồn, dữ liệu và kết quả của tiểu luận cuối kỳ học phần *Kỹ thuật lập trình trong Điện tử –
Viễn thông*, đề TL02-G. Báo cáo in chỉ có các hàm chính; kho này chứa đầy đủ mọi thứ để chạy lại
và lấy ra từng số liệu, hình vẽ, sơ đồ trong báo cáo.

**Bài toán.** Tín hiệu vào gồm một sin 12 Hz (tín hiệu hữu ích, biên độ 1,0) và một sin 30 Hz
(nhiễu, biên độ 0,5), lấy mẫu 1000 Hz trong 2 s. Chương trình thiết kế hai bộ lọc FIR thông thấp
bằng cửa sổ Hamming, cùng tần số cắt 20 Hz, có 101 hệ số (bậc 100) và 301 hệ số (bậc 300). Sau đó
chương trình lọc tín hiệu và đo mức giảm nhiễu, mức thay đổi của tín hiệu hữu ích và độ trễ.

| Kết quả chính | N = 101 | N = 301 |
|---|---|---|
| Độ lợi tại 12 Hz | −1,26 dB | +0,03 dB |
| Độ lợi tại 30 Hz | −22,07 dB | −67,61 dB |
| Độ trễ | 50 ms | 150 ms |
| RMSE sau lọc | 0,0996 | 0,0021 |

## Demo: chạy thử bằng copy – dán

Thư mục `demo` có hai tệp độc lập, không cần tải kho về. Mỗi tệp tự sinh tín hiệu, thiết kế
hai bộ lọc, in bảng kết quả và vẽ tín hiệu trước, sau khi lọc.

| Phần mềm | Tệp | Cách chạy |
|---|---|---|
| Python | [`demo/so_sanh_fir.py`](demo/so_sanh_fir.py) | Dán vào một tệp Python mới rồi chạy. Cần NumPy và Matplotlib: `pip install numpy matplotlib` |
| Scilab | [`demo/so_sanh_fir.sce`](demo/so_sanh_fir.sce) | Dán vào SciNotes rồi bấm Execute (F5), hoặc dán thẳng vào cửa sổ lệnh |

Mở tệp trên GitHub rồi bấm nút **Copy raw file** ở góc phải phía trên phần mã để chép toàn bộ.
Cả hai phần mềm đều phải in ra:

```
  N  12 Hz (dB)  30 Hz (dB)  Tre (ms)    RMSE
101       -1.26      -22.07      50.0  0.0996
301        0.03      -67.61     150.0  0.0021
```

Muốn thử tham số khác thì sửa các dòng ở mục "Tham số" đầu tệp, ví dụ `FC` (Python) hoặc `fc`
(Scilab), rồi chạy lại. Các tệp trong `python` và `scilab` dùng chung dữ liệu với nhau nên cần tải
cả kho về, xem mục "Cách chạy".

## Nội dung kho

| Thư mục, tệp | Nội dung |
|---|---|
| `demo/` | Hai tệp độc lập để copy – dán chạy thử |
| `python/` | Chương trình chính viết bằng Python |
| `python/data/tin_hieu_vao.csv` | Dữ liệu vào: 2000 mẫu, ba cột `t_s`, `s_sach`, `x_vao` |
| `python/ket_qua/` | Bảng CSV và hình PNG dùng trong báo cáo |
| `scilab/doi_chieu.sce` | Đối chiếu kết quả bằng Scilab |
| `nhat_ky/` | Nội dung màn hình khi chạy từng chương trình, để so với kết quả của bạn |

| Tệp Python | Việc làm |
|---|---|
| `tham_so.py` | Chứa mọi tham số của bài toán |
| `sinh_du_lieu.py` | Sinh tín hiệu, ghi và đọc tệp CSV |
| `bo_loc.py` | Thiết kế bộ lọc FIR, lọc, tính đáp ứng tần số |
| `danh_gia.py` | Đo biên độ, độ lợi (dB), độ trễ, RMSE, dải chuyển tiếp |
| `main.py` | Chương trình chính: so sánh hai bộ lọc, quét số hệ số N, vẽ 8 hình |
| `kiem_thu.py` | Hai ca kiểm thử KT1 và KT2 (18 mục) |
| `thi_nghiem.py` | Thí nghiệm bổ sung TN0 – TN3 |
| `ve_do_thi.py` | Các hàm vẽ đồ thị |
| `ve_so_do.py` | Vẽ sơ đồ khối và hai lưu đồ của Chương 3 |

## Cài đặt

- Python 3.10 trở lên. Cài hai thư viện bằng lệnh `pip install -r requirements.txt`, chạy tại
  thư mục `python`.
- Scilab, chỉ cần cho bước đối chiếu.

Môi trường đã chạy: Windows 10 64 bit, Python 3.11.3, NumPy 2.4.3, Matplotlib 3.10.8,
Scilab 2027.0.0.

## Cách chạy

**Python.** Mở cửa sổ lệnh tại thư mục `python` rồi chạy lần lượt:

```
python sinh_du_lieu.py
python kiem_thu.py
python main.py
python thi_nghiem.py
python ve_so_do.py
```

Kết quả được ghi vào `python/ket_qua`. Chương trình không có thành phần ngẫu nhiên, nên lần chạy
nào cũng ra đúng các tệp đang có trong kho và đúng nội dung trong thư mục `nhat_ky`.

**Scilab.** Chạy sau `main.py`, vì Scilab đọc lại hệ số do Python tính. Mở Scilab, mở
`scilab/doi_chieu.sce` trong SciNotes rồi bấm Execute (F5). Tệp tự tìm dữ liệu trong thư mục
`python`, nên không cần chuyển thư mục làm việc.

## Hình và bảng trong báo cáo lấy từ đâu

| Trong báo cáo | Chạy | Kết quả nằm ở |
|---|---|---|
| Hình 2.1 | `thi_nghiem.py` (TN0) | `ket_qua/hinh9_cua_so.png` |
| Số búp phụ ở mục 2.2.1 và mục 5.2 | `thi_nghiem.py` (TN0) | `nhat_ky/thi_nghiem.txt` |
| Hình 3.1 | `ve_so_do.py` | `ket_qua/so_do_khoi.png` |
| Hình 3.2 | `ve_so_do.py` | `ket_qua/luu_do_main.png` |
| Hình 3.3 | `ve_so_do.py` | `ket_qua/luu_do_tre.png` |
| Bảng 4.2 | `sinh_du_lieu.py` | `data/tin_hieu_vao.csv` (80 mẫu đầu) |
| Hình 4.1, Bảng 4.3, Bảng 4.4 | `kiem_thu.py` | `nhat_ky/kiem_thu.txt` |
| Hình 4.2 | `scilab/doi_chieu.sce` | `nhat_ky/scilab.txt` |
| Hình 5.1 đến Hình 5.8 | `main.py` | `ket_qua/hinh1_…` đến `ket_qua/hinh8_…` (Hình 5.*k* là `hinh`*k*) |
| Bảng 5.1 | `main.py` | `ket_qua/bang_so_sanh.csv` |
| Bảng 5.2 | `thi_nghiem.py` (TN1) | `ket_qua/dai_chuyen_tiep.csv` |
| Bảng 5.3 | `main.py` | `ket_qua/quet_N.csv` |
| N = 187 ở mục 5.4.2 | `thi_nghiem.py` (TN2) | `nhat_ky/thi_nghiem.txt` |
| Bảng 5.4 | `thi_nghiem.py` (TN3) | `ket_qua/doi_tham_so.csv` |
| Hệ số của hai bộ lọc | `main.py` | `ket_qua/he_so_101.csv`, `ket_qua/he_so_301.csv` |

Bảng 2.1 và Bảng 2.3 được tính tay theo các công thức (2.1), (2.6) và (2.7) trong báo cáo. Bảng 2.2
lấy số liệu từ tài liệu tham khảo.

## Đổi một tham số

Sửa một dòng trong `python/tham_so.py` rồi chạy lại `python main.py`. Ví dụ, đổi `FC = 20.0` thành
`FC = 25.0` thì màn hình in ra:

| N | 12 Hz (dB) | 30 Hz (dB) | Trễ (ms) | RMSE |
|---|---|---|---|---|
| 101 | −0,26 | −12,18 | 50,0 | 0,0895 |
| 301 | −0,00 | −40,50 | 150,0 | 0,0034 |

Tần số cắt tăng nên tín hiệu 12 Hz được giữ tốt hơn, nhưng 30 Hz lọt qua nhiều hơn. Độ trễ không
đổi vì chỉ phụ thuộc số hệ số N và tần số lấy mẫu.

Lưu ý khi đổi tham số:

- Chỉ `main.py` đọc `tham_so.py`. `kiem_thu.py` và `thi_nghiem.py` dùng tham số cố định của báo cáo
  nên kết quả của chúng không đổi.
- `N_THAP` và `N_CAO` phải là số lẻ, nếu không hàm `thiet_ke_fir` báo lỗi.
- `doi_chieu.sce` dùng `fc = 20` cố định, nên sau khi đổi `FC` thì phần đối chiếu sẽ báo lệch.
- Muốn các tệp trong `ket_qua` khớp lại với báo cáo, hãy trả tham số về như cũ rồi chạy lại
  `python main.py`.

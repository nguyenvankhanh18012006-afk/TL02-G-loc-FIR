// Đối chiếu bằng Scilab: thiết kế lại hai bộ lọc bằng hàm wfir, lọc cùng tệp dữ liệu rồi đo.
// Chạy sau main.py: mở tệp này trong SciNotes rồi bấm Execute (F5).
py = get_absolute_file_path("doi_chieu.sce") + "../python/";  // thư mục chương trình Python
fs = 1000; fc = 20;
d = csvRead(py + "data/tin_hieu_vao.csv", ",", ".", "double", [], [], [], 1);
x = d(:, 3)';                               // cột 3: tín hiệu có nhiễu
for N = [101 301]
    [h, hm, fr] = wfir("lp", N, [fc/fs 0], "hm", [0 0]);  // thông thấp, cửa sổ Hamming
    h = h / sum(h);
    h_py = csvRead(py + "ket_qua/he_so_" + string(N) + ".csv")';  // hệ số do Python tính
    y = conv(x, h); y = y(1:length(x));
    X = abs(fft(x($-fs+1:$))); Y = abs(fft(y($-fs+1:$)));  // 1 s cuối: vạch k ứng với k Hz
    g = 20 * log10(Y([13 31]) ./ X([13 31]));              // chỉ số 13: 12 Hz; chỉ số 31: 30 Hz
    yb = conv([zeros(1, 100) ones(1, 900)], h);
    tre = find(yb >= 0.5, 1) - 101;                        // bước nhảy ở mẫu thứ 101
    mprintf("N = %d: lech he so %.1e, 12 Hz %.2f dB, 30 Hz %.2f dB, tre %d ms\n", ..
            N, max(abs(h - h_py)), g(1), g(2), tre);
end

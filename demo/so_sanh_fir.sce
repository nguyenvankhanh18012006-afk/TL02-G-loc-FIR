// TL02-G: so sánh hai bộ lọc FIR thông thấp cùng tần số cắt nhưng khác bậc.
// Cách dùng: chép toàn bộ tệp này, dán vào cửa sổ lệnh Scilab hoặc SciNotes rồi chạy.
// Không cần tệp nào khác.

// ===== Tham số: đổi ở đây rồi chạy lại =====
fs = 1000;            // tần số lấy mẫu (Hz)
T = 2;                // độ dài tín hiệu (s)
f1 = 12; a1 = 1;      // tín hiệu hữu ích: tần số (Hz), biên độ
f2 = 30; a2 = 0.5;    // nhiễu: tần số (Hz), biên độ
fc = 20;              // tần số cắt chung (Hz)
cac_N = [101 301];    // số hệ số của các bộ lọc (số lẻ)

// ===== Sinh tín hiệu, lọc và đo =====
t = (0:fs*T-1) / fs;
s = a1 * sin(2*%pi*f1*t);
x = s + a2 * sin(2*%pi*f2*t);
cac_y = [];
mprintf("  N  12 Hz (dB)  30 Hz (dB)  Tre (ms)    RMSE\n");
for N = cac_N
    n = 0:N-1; M = (N-1)/2;                              // M: vị trí tâm
    h = 2*fc/fs * sinc(2*%pi*fc/fs*(n-M));               // công thức (2.3); sinc(u) = sin(u)/u
    h = h .* (0.54 - 0.46*cos(2*%pi*n/(N-1)));           // cửa sổ Hamming (2.4)
    h = h / sum(h);                                      // chuẩn hoá (2.5)
    y = conv(x, h); y = y(1:length(x));                  // tích chập (2.2)
    X = abs(fft(x($-fs+1:$))); Y = abs(fft(y($-fs+1:$))); // phổ của 1 s cuối
    g = 20*log10(Y([f1 f2]+1) ./ X([f1 f2]+1));          // độ lợi tại f1 và f2
    yb = conv([zeros(1,100) ones(1,900)], h);            // đáp ứng với bước nhảy ở mẫu 101
    d = find(yb >= 0.5, 1) - 101;                        // độ trễ (mẫu)
    rmse = sqrt(mean((y($-fs+1:$) - s($-fs+1-d:$-d)).^2)); // sai số sau khi bù trễ
    mprintf("%3d%12.2f%12.2f%10.1f%8.4f\n", N, g(1), g(2), d*1000/fs, rmse);
    cac_y = [cac_y; y];
end

// ===== Vẽ tín hiệu vào và các đầu ra (nét đứt: tín hiệu sạch) =====
scf(); k = find(t <= 0.6); so_o = length(cac_N) + 1;
subplot(so_o, 1, 1); plot(t(k)*1000, s(k), "k--"); plot(t(k)*1000, x(k), "b");
title("Tín hiệu vào");
for i = 1:length(cac_N)
    subplot(so_o, 1, i+1); plot(t(k)*1000, s(k), "k--"); plot(t(k)*1000, cac_y(i,k), "r");
    title("Sau lọc, N = " + string(cac_N(i)));
end
xlabel("Thời gian (ms)");

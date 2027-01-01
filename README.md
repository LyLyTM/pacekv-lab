# pacekv-lab

Kiểm kê (census) chính xác bằng `Fraction` những gì arXiv:2612.44317 —
*PaceKV: Progressive Coding of Shared Activations for Autoregressive
Video Diffusion* (Ouyang, Chen, Ding, Fu, Zhu, Liang; nộp 28/12/2026)
— khóa được và không khóa được. Repo này **không chạy hệ gốc** (giữ
đầu vào chung của phép chiếu key/value ở độ chính xác đầy đủ khi còn
chỗ, mã hóa mỗi phiên bản block một lần rồi cắt ngắn dần bitstream;
bit dẫn đầu mã hóa chung xuyên frame theo từng kênh, bit sau tinh
chỉnh từng frame). Nó chỉ làm số học trên headline: trên ba backbone,
PaceKV-D giảm LPIPS **56,4–62,8%** so với XQuant-2 ở cùng peak cache;
PaceKV-C dùng ít hơn **67,4–83,1%** peak cache so với VAR-Q-6 đồng
thời PSNR cao hơn **4,07–5,18 dB**; trên Self Forcing, trì hoãn lượng
tử 4-bit ở cùng peak cache giảm LPIPS tới tham chiếu BF16 **43,8%**
trên 84 frame mà cả hai lịch cùng đọc lịch sử 4-bit.

## Abstract không in gì

Tên ba backbone và đầu mút dải nào ứng backbone nào; LPIPS/PSNR/peak
cache tuyệt đối hai phía ở từng backbone; số video/prompt/frame mỗi
video, độ phân giải, số bước khuếch tán; cấu hình XQuant-2/VAR-Q-6
ngoài tên gọi; chi phí mã hóa/giải mã và độ trễ; bộ nhớ trung bình
(không chỉ đỉnh); phân tán/seed/CI.

## Phát hiện chính (số minh họa được ghi rõ là minh họa)

- **Hai headline là hai biến thể, hai baseline, hai metric khác nhau**:
  PaceKV-D so LPIPS với XQuant-2 ở *cùng* peak cache; PaceKV-C so
  peak cache + PSNR với VAR-Q-6. Abstract không thiết lập một điểm
  Pareto duy nhất vừa giảm LPIPS 62,8% vừa cắt cache 83,1% vừa tăng
  PSNR 5,18 dB; ghép ba đầu mút tốt nhất thành một cấu hình là suy
  diễn không có căn cứ trong abstract.
- **LPIPS còn 43,6%/37,2%** ở hai đầu dải; đảo ngược, XQuant-2 cao
  hơn PaceKV-D **129,36–168,82%** tương đối. Tiết kiệm tuyệt đối phụ
  thuộc nền không in: nền minh họa 0,05/0,10/0,20/0,40 cho tiết kiệm
  0,0282–0,0314 / 0,0564–0,0628 / 0,1128–0,1256 / 0,2256–0,2512.
  Trung bình ba backbone bị chặn **[58,53%; 60,67%]** nếu hai đầu mút
  đều đạt được, nhưng backbone giữa và cách gộp (mean tỉ lệ hay
  pooled theo frame) đều trống.
- **Baseline mạnh hơn ăn mòn headline nhanh**: baseline có LPIPS bằng
  0,90/0,80/0,60/0,50 lần XQuant-2 thì mức giảm còn
  51,56–58,67% / 45,50–53,50% / 27,33–38,00% / 12,80–25,60%; hòa vốn
  khi baseline đạt 43,6%/37,2% LPIPS của XQuant-2.
- **Cache còn 32,6%/16,9%**, tức peak cache VAR-Q-6 gấp **3,07x/5,92x**
  PaceKV-C; trung bình ba backbone bị chặn [72,63%; 77,87%]. Nếu số
  phần tử không đổi và nền là 6 bit/phần tử (minh họa theo tên gọi),
  tương đương 1,956/1,014 bit/phần tử — nhưng PaceKV mã hóa đầu vào
  chung thay vì K/V riêng nên số phần tử thực tế khác, abstract không
  cho phép khóa con số bit hiệu dụng này. Chỉ peak được báo: cache
  trung bình theo thời gian và chi phí tính toán mã hóa/giải mã đều
  trống, nên "ít bộ nhớ đỉnh hơn" chưa khóa "nhanh hơn" hay "ít bộ
  nhớ trung bình hơn theo cùng tỉ lệ".
- **PSNR +4,07/+5,18 dB = MSE còn 39,17%/30,34%** (giảm
  60,83%/69,66%). PSNR tuyệt đối trống: nền minh họa 20/25/30 dB cho
  PaceKV-C 24,07–25,18 / 29,07–30,18 / 34,07–35,18 dB — cùng một
  headline dB nằm ở vùng chất lượng rất khác nhau tùy nền. Đầu mút
  PSNR và đầu mút cache có cùng backbone hay không cũng không in:
  backbone cắt cache nhiều nhất chưa chắc là backbone tăng PSNR nhất.
- **43,8% là trên cửa sổ chọn lọc 84 frame**, không phải toàn video:
  tổng số frame không in. Nếu ngoài cửa sổ gain bằng 0 và LPIPS nền
  mỗi frame bằng nhau (minh họa trọng số frame), toàn video còn
  29,20%/21,90%/14,60%/10,95% tại tổng 126/168/252/336 frame. Số
  video/prompt đứng sau 84 frame cũng trống, frame trong cùng video
  tương quan nên n hiệu dụng nhỏ hơn số frame.
- **Ý nghĩa thống kê không khóa được**: chênh LPIPS tuyệt đối ở nền
  minh họa 0,10 là 0,0564 (đầu thấp); n ghép cặp để tách ở z=1,96 là
  ~3,0/12,1/48,3 tại độ lệch chuẩn chênh lệch 0,05/0,10/0,20 — cả n
  lẫn phân tán đều không in nên không kết luận được.

## Chạy

```bash
python3 -m unittest -v   # 10 test
python3 benchmark.py     # 6 bảng census
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact `Fraction` census of the PaceKV headlines (arXiv:2612.44317):
PaceKV-D cuts LPIPS 56.4–62.8% vs XQuant-2 at matched peak cache
(remaining 43.6%/37.2%; the baseline is 129–169% higher in reverse),
while PaceKV-C uses 67.4–83.1% less peak cache than VAR-Q-6
(3.07x/5.92x smaller) with PSNR +4.07–5.18 dB (MSE down to
39.17%/30.34%). The two headlines are different variants, baselines
and metrics, so no single Pareto point combining all best endpoints
is established; absolute LPIPS/PSNR/cache, backbone names, n and CIs
are absent from the abstract, and the 43.8% delayed-quantization gain
covers a selected 84-frame window, not necessarily whole videos.

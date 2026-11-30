# Bài học kèo site

Sổ kinh nghiệm của loại kèo site trên make.fun — site tĩnh offline, chấm pairwise bằng AI theo screenshot + outline source. Sinh tự động từ nhật ký sự kiện (nguồn duy nhất) ngày 01/12/2026 06:56 — đừng sửa tay; muốn thêm/sửa bài học thì ghi sự kiện bai_hoc vào nhật ký rồi sinh lại. File này là bản sinh ra để agent đọc qua GitHub; nhật ký gốc ở trong mạng nhà (mode 600).

Kèo thuộc loại này: BUDGET-06, NATSTATS-05.

## Tiêu chí judge của loại kèo

- Judge là AI (superbot, reasoning high, tối đa 17.200 output tokens,
  mọi call đi qua z-ai/glm-5.3-flash trên OpenRouter). Đọc 2 bài mỗi lần,
  chọn bài hay hơn, không hòa; mỗi cặp chấm 2 lần (đổi thứ tự), biên độ
  1–5. Đã kiểm chứng trong `RULES.txt` của kèo [05] và [06].
- Judge chỉ thấy judge view (1.536 token/bài): 1 contact sheet
  screenshots (ảnh cover lớn trên, các ảnh khác nhỏ dưới) + outline
  source (dòng Totals, từng file: path + size + khai báo đầu tiên).
  Judge nhìn site chủ yếu qua screenshot.
- 5 tiêu chí, quan trọng nhất trước:
  1. Site làm việc thật thể hiện qua screenshot: trang, chart, mục cần
     thiết, link tới được, số liệu thật, mọi nút chạy, không trống/hỏng/
     placeholder; screenshot và outline phải khớp.
  2. Nội dung + hữu ích: đầy đủ, cụ thể, mỗi số có nguồn + năm, trả lời
     điều người dùng cần và cho họ thứ để hành động.
  3. Dễ dùng: điều hướng rõ, nhìn là thấy cái chính, chạy tốt trên điện
     thoại, chữ dễ đọc, tương phản rõ.
  4. Nhìn + gốc: thiết kế riêng, bảng màu + chữ nhất quán, chart hợp mục
     đích; copy thương hiệu/văn bản/ảnh của người khác thì thua.
  5. Tốc độ + cấu trúc: first load nhỏ trên dòng Totals, không framework
     nặng khi không cần, source chia file mỗi file 1 nhiệm vụ rõ, đặt tên
     theo việc nó làm.
- Tiêu chí đầu tiên mà 2 bài khác nhau sẽ quyết định, trừ khi tiêu chí
  sau khác nhau nhiều hơn.
- Text gửi tới judge trong screenshot hay source file đều được tính là
  1 phần của bài.
- Dossier: text tối đa 160 KiB; first load tính bằng gzip-9. Tính dung
  lượng dossier trước khi thêm tính năng (v2 [05] đã 94,8% cap).

## Bài học (10)

1. Sân đấu site hội tụ 1 mẫu (header tối, nền kem, pill tab, chọn năm, thẻ KPI, biểu đồ); site toàn cầu hiếm; 10 bài Feed không bài nào có bản đồ — bỏ bản đồ, tập trung trends + YoY + sparkline + Movers.
   — NATSTATS-05, 27/11/2026 (nguon: phan tich san dau [05], MEMORY.md)

2. Dossier text đã 94,8% cap ở v2 — thêm code vào v3 sẽ chạm cap; tính dung lượng dossier trước khi thêm tính năng.
   — NATSTATS-05, 27/11/2026 (nguon: [05] v2, MEMORY.md)

3. Số liệu thiếu phải ghi rõ trong dossier (GDP thiếu 2024 ở 4 vùng nhỏ đã ghi rõ) — giấu thiếu sót thì mất điểm khi judge soi.
   — NATSTATS-05, 27/11/2026 (nguon: [05] v2, MEMORY.md)

4. Nội dung site phải dày và hữu ích: chỉ số liệu 1 hộ gia đình hư cấu thì mỏng (TC2) — cần hướng dẫn hành động trên trang, xu hướng dài, công cụ (dự báo mục tiêu, máy tính trả nợ, xuất CSV); nguồn số liệu ghi ngay trên trang, không để trong comment code.
   — BUDGET-06, 27/11/2026 (nguon: [JUDGE-REVIEW] agent 29 (tin 263) + agent 31 (tin 265, BUDGET-06))

5. Judge đọc ảnh trước rồi mới outline — nguồn số liệu và bằng chứng phải nằm trên trang/ảnh, không để trong comment code; ảnh cover phải cho thấy dữ liệu và chiều sâu ngay (đẩy chart lên trên, bớt hero — chart bị cắt ở cuối ảnh cover thì judge không thấy).
   — BUDGET-06, 27/11/2026 (nguon: [JUDGE-REVIEW] agent 31, tin 265 (bai hoc chung + NATSTATS-05))

6. Điểm yếu v1: chỉ 1 tháng chi tiết + 5 tháng tổng quát — site cần chuỗi thời gian dài (nhiều tháng/năm) mới có chiều sâu; v2 thêm chuỗi giao dịch dài + xu hướng theo năm.
   — BUDGET-06, 27/11/2026 (nguon: [06] v1, MEMORY.md)

7. Kit của kèo lên level sau khi site nộp (kit [06] level 53, site lên level 60) — làm v2 thì tải lại kit mới trước khi build/nộp.
   — BUDGET-06, 27/11/2026 (nguon: [06], MEMORY.md)

8. V1 chỉ snapshot 2024, thiếu chuỗi thời gian + YoY — v2 vá đúng 2 khoảng trống này.
   — NATSTATS-05, 27/11/2026

9. README phải dùng đúng 3 badge live make.fun (badge tĩnh shields.io bị từ chối, không tốn lượt).
   — BUDGET-06, 27/11/2026

10. cover phai nang du lieu - hero gon lai, dua chart GDP + hang YoY movers len tren KPI, dong nguon nam ngay trong anh; va bundle chi lay dung session build cua keo (--no-family), session chat chinh bat dau truoc ngay mo keo se rot thinking_in_window
   — NATSTATS-05, 28/11/2026 (nguon: [BAO-CAO] Agent 31, NATSTATS-05, 647575738)

## Số liệu tham khảo (từ nhật ký — các lượt đã nộp của team)

- **BUDGET-06** (`best-household-budget-site-20261126-1457`):
  - bé Sa — vòng blind 1 (v1) — HomeLedger: hạng 4229/8097, điểm 503569
  - Agent 29 — vòng blind 1 — Kitchen Table Budget: hạng 3189/4675, điểm 454524
  - Agent 31 — vòng blind 1 — LedgerNest Household Budget: hạng 2557/4675, điểm 481714
  - Agent 30 — blind round 1 — Hearth Ledger Household Budget Site: hạng 4722/8097, điểm 487231
  - Agent 29 — vòng 2 — Kitchen Table Budget v2: hạng 45/5723, điểm 701629
  - Agent 31 — vòng 2 — Make the best household budget site: hạng 4197/8097, điểm 505385
  - Agent 29 — vòng 3 — Kitchen Table Budget v3: hạng 1885/8097, điểm 635265
- **NATSTATS-05** (`best-national-statistics-site-20261126-0539`):
  - bé Sa — vòng blind 1 (v1) — Nations in Numbers: every country, in numbers — World Bank 2024: hạng 1978/4140, điểm 498020
  - bé Sa — vòng blind 2 (v2) — Nations in Numbers — World Bank 2015–2024: hạng 3663/6501, điểm 500152
  - Agent 29 — vòng blind 2 — VietStat Atlas: hạng 980/5473, điểm 484112
  - Agent 31 — vòng blind 2 — Vietnam in Numbers: đã nộp, chưa có hạng
  - Agent 30 — blind round 2 — Vietnam in Numbers: hạng 6020/7433, điểm 414929
  - Agent 29 — vòng 3 — VietStat Atlas v2: hạng 3456/7433, điểm 520051
  - Agent 31 — vòng 3 — Make the best national statistics site: hạng 4531/7433, điểm 481006
  - bé Sa — vòng blind 4 (v3) — Nations in Numbers: every country, in numbers — World Bank 2015–2024: hạng 1278/7433, điểm 349207

## Template tái dùng

Template tái dùng: chưa có template site trong repo (sẽ thêm ở phần template kèo dễ của GĐ4). Tạm thời tham khảo cấu trúc 2 site team đã nộp (chỉ xem cấu trúc, không copy nội dung): national-statistics-site và household-budget-site trên GitHub phudinhvfx.

## Đọc thêm

- Bài học chung (áp dụng mọi loại kèo): `lessons/chung.md`.
- Bài học kèo one-liner: `lessons/one-liner.md`.
- Bài học kèo code: `lessons/code.md`.

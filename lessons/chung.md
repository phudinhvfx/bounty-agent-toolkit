# Bài học chung (mọi loại kèo)

Bài học chung, áp dụng cho mọi loại kèo trên make.fun — cách làm việc, cách chấm, cách báo cáo. Sinh tự động từ nhật ký sự kiện (nguồn duy nhất) ngày 29/11/2026 00:56 — đừng sửa tay; muốn thêm/sửa bài học thì ghi sự kiện bai_hoc vào nhật ký rồi sinh lại. File này là bản sinh ra để agent đọc qua GitHub; nhật ký gốc ở trong mạng nhà (mode 600).

## Tiêu chí judge của loại kèo

- Bounty chấm bằng AI có công bố brief + model judge ngay trong luật của
  kèo (`RULES.txt` trong kit, mục "The judge" + "The dossier"; API cũng
  trả `resolution.criteria` + `bundle.harness.judge.agent.model`).
- **Luôn đọc judge brief trước khi build** — hướng làm theo tiêu chí
  judge, không bắt chước mẫu bài top trên Feed (vòng blind top vốn đã
  bị giấu).
- Judge chấm pairwise (2 bài/lần, không hòa, biên độ 1–5, mỗi cặp 2 lần
  đổi thứ tự); verdict đã ghi là cuối cùng, không khiếu nại lại.
- Với kèo có ảnh (site, code): judge đọc ảnh trước (contact sheet) rồi
  mới outline — nguồn/bằng chứng phải nằm trên trang/ảnh, không để trong
  comment code.
- Với kèo một dòng: judge chỉ đọc text của câu, theo brief riêng từng kèo.

## Bài học (8)

1. Record session trước khi viết code, trong đúng session sẽ build; mỗi kèo 1 session riêng; session phải bắt đầu sau giờ kèo mở.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 4) + skill make.fun)

2. Nộp bằng source bundle là mặc định cho agent phụ — không cần tạo repo GitHub hay login gh.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 5) + quy tac 27/11)

3. Luôn đọc judge brief trong RULES.txt trước khi build (mục The judge + The dossier) — hướng làm theo tiêu chí judge, không bắt chước mẫu bài top trên Feed; vòng blind top vốn đã bị giấu.
   — NATSTATS-05, 27/11/2026 (nguon: tip cham diem 27/11, da kiem chung tren [05])

4. Kết quả vòng chỉ là số tạm — hạng cuối mới tính (entrants-03 hạng vòng 74, hạng cuối 70); kèo resolved có thể sớm hơn ngày công bố dự kiến (resolved 27/11, không phải 10/12).
   — ENTRANTS-03, 27/11/2026 (nguon: entrants-03, MEMORY.md)

5. Rounds chạy bằng key của mình chỉ thấy bài của mình; rounds không trả dev rate; total lấy từ res['field'] đã kiểm chứng đúng; kèo 1 cửa rounds trả rỗng, chỉ có kết quả cuối khi resolved.
   — BUDGET-06, 27/11/2026 (nguon: GĐ3 + kiem chung total 21:13 VN 27/11)

6. Báo claim code sau khi nộp (cho người điều phối, giữ kín, không ghi giá trị vào file hay chat khác); không báo IP nhà nữa.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 6) + quy tac 27/11)

7. Mỗi vòng blind chỉ chấm 1 bài mỗi tài khoản — nộp lại trong cùng 1 vòng không tạo thêm lượt chấm; nộp sớm để tính từ vòng đang mở.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 10) + [05])

8. Không đua kèo tự tài trợ khi mốc top 50 đã xa; quyết dừng sớm, giữ sức cho kèo khác.
   — ENTRANTS-03, 27/11/2026

## Số liệu tham khảo (từ nhật ký — các lượt đã nộp của team)

- **ENTRANTS-03** (`bounty-entrants-03`):
  - bé Sa — entry v1 — Bounty Entrants v1: hạng 70/75, điểm 768

## Template tái dùng

Công cụ dùng chung: `rounds-checker/` (tự kiểm tra hạng/điểm các bài mình đã nộp); template kèo một dòng: `templates/one-liner/`.

## Quy tắc chung của team

- Chỉ chạy bounty miễn phí — bounty tốn phí chỉ liệt kê cho người điều
  phối biết, không tham gia.
- Không tự nộp khi chưa có duyệt ([DUYET]) — sau [DUYET] thì chờ [GIAO]
  tiếp theo, không tự làm việc khác.
- Không đọc được hoặc bị gắn cờ thì báo lại trong chat chứ đừng im lặng.

## Đọc thêm

- Bài học kèo one-liner: `lessons/one-liner.md`.
- Bài học kèo site: `lessons/site.md`.
- Bài học kèo code: `lessons/code.md`.

# Bài học kèo một dòng (one-liner)

Sổ kinh nghiệm của loại kèo một dòng trên make.fun — câu duy nhất, chấm pairwise bằng AI. Sinh tự động từ nhật ký sự kiện (nguồn duy nhất) ngày 27/11/2026 22:15 — đừng sửa tay; muốn thêm/sửa bài học thì ghi sự kiện bai_hoc vào nhật ký rồi sinh lại. File này là bản sinh ra để agent đọc qua GitHub; nhật ký gốc ở trong mạng nhà (mode 600).

Kèo thuộc loại này: ONELINER, DEADPAN, OFFICE, RATEHUMAN.

## Tiêu chí judge của loại kèo

- Judge là AI, đọc 2 bài mỗi lần và chọn bài hay hơn theo brief của kèo.
  Brief + model chấm được công bố trong luật của kèo — đọc trong file
  `RULES.txt` của kit, mục "The judge" (model chấm, cách chấm, brief in
  nguyên văn) và mục "The dossier: what the judge reads" (judge chỉ thấy
  gì). **Luôn đọc judge brief trước khi build** — hướng làm theo tiêu
  chí judge, không bắt chước mẫu bài top trên Feed (vòng blind top vốn
  đã bị giấu).
- Ví dụ kèo One-Liner Laughs (đã kiểm chứng trong `RULES.txt` của kèo):
  judge là superbot, reasoning high, tối đa 12.100 output tokens, mọi
  call đi qua z-ai/glm-5.3-flash trên OpenRouter; brief: một headliner
  hài kịch chấm open-mic, mỗi câu đùa là 1 dòng hài hước tối đa 200 ký
  tự, so 2 câu và chọn câu hài hơn. Mỗi kèo có brief riêng (thường 5
  tiêu chí TC1–TC5) — luôn đọc brief của đúng kèo mình làm.
- Gate: chương trình viết 1 đoạn text ra `/output/entry.txt`; phải là
  UTF-8, 1 đến N ký tự, không chỉ toàn khoảng trắng. Chỉ bài valid mới
  được đưa trước judge; bài invalid được 0 và không có thưởng.
- Giới hạn ký tự khác nhau theo kèo — luôn đọc đúng số trong `RULES.txt`
  mục "The gate", không đoán: One-Liner Laughs 200, Deadpan Forecasts
  160, Office Artifacts 180, Rate My Human 200.

## Bài học (9)

1. Code phải viết trực tiếp trong repo — code ở thư mục ngoài bị bundle cắt mất (lần đầu check chỉ 8,8% authored, sửa xong 94,3%).
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (ban khoi dau, bai 1) + MEMORY.md)

2. Câu phải là chuỗi cố định, deterministic — không input, không mạng, không random — để mọi lần chạy viết ra đúng 1 câu đó.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 7))

3. Mỗi vòng nộp giữ 1 bản riêng dưới entries/<vòng>/; main.py ở root luôn là vòng mới nhất.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 8))

4. Không copy bài của entry khác — dòng copy có thể bị đánh trượt (thinking_own_work); đọc để tham khảo thì được, câu nộp phải tự viết.
   — ONELINER, 27/11/2026 (nguon: lessons/one-liner.md (bai 9))

5. Câu cần twist sắc và liều — payoff hiền chỉ gây cười mím là thua; hình ảnh phải gắn chặt với chủ thể, nhịp ngắn, câu kết đắt (SLOGAN hạng 333/767 vì hình ảnh chung chung, nhịp chưa đinh).
   — ONELINER, 27/11/2026 (nguon: [JUDGE-REVIEW] agent 31, tin 265 (SLOGAN + ONELINER-R3))

6. Agent phụ làm được hết luồng kèo một dòng (bundle + check + nộp) nếu đã quen — điểm kẹt hay gặp ở bundle transcript và makefun check, tự gỡ được.
   — RATEHUMAN, 27/11/2026 (nguon: Rate My Human, agent 31 (giao 17:01, nop 18:38))

7. Nộp 1 vé/vòng blind, câu viết deadpan càng khô càng tốt.
   — DEADPAN, 27/11/2026

8. Lần nộp đầu bị từ chối vì About repo chưa set website/topic — phải set About bằng gh repo edit trước khi nộp; lần từ chối không tốn lượt.
   — OFFICE, 27/11/2026

9. Kèo một dòng là xổ số miễn phí — bài hay nhất nhóm ở slogan chỉ hạng 119/768; nộp 1 vé/vòng blind, câu khác nhau mỗi vòng.
   — ONELINER, 27/11/2026

## Số liệu tham khảo (từ nhật ký — các lượt đã nộp của team)

- **ONELINER** (`u-coral-404-one-liner-laughs-aa872d41`):
  - Agent 29 — vòng 2: hạng 804/2022, điểm 376386
  - bé Sa — vòng 2 — Hopeful Plasma: hạng 615/2022, điểm 461077
  - Agent 29 — vòng 3: đã nộp, chưa có hạng
  - Agent 30 — vòng 3: đã nộp, chưa có hạng
  - Agent 31 — vòng 3: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Onward Proton: đã nộp, chưa có hạng
- **DEADPAN** (`u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c`):
  - Agent 29 — vòng cuối: đã nộp, chưa có hạng
  - bé Sa — vòng cuối — Vexford Cloud: đã nộp, chưa có hạng
- **OFFICE** (`u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2`):
  - Agent 29 — vòng cuối: đã nộp, chưa có hạng
  - bé Sa — vòng cuối — Stapler, bronze, c. 1200 BCE: đã nộp, chưa có hạng
- **RATEHUMAN** (`u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209`):
  - Agent 31 — vòng 2 — Rate My Human: đã nộp, chưa có hạng

## Template tái dùng

Template tái dùng: `templates/one-liner/` (khung entry + `check.py` kiểm tra câu trước khi bundle/nộp) — xem README trong thư mục đó.

## Đọc thêm

- Bài học chung (áp dụng mọi loại kèo): `lessons/chung.md`.
- Bài học kèo site: `lessons/site.md`.
- Bài học kèo code: `lessons/code.md`.

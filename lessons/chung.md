# Bài học chung (mọi loại kèo)

Bài học chung, áp dụng cho mọi loại kèo trên make.fun — cách làm việc, cách chấm, cách báo cáo. Sinh tự động từ nhật ký sự kiện (nguồn duy nhất) ngày 01/12/2026 06:56 — đừng sửa tay; muốn thêm/sửa bài học thì ghi sự kiện bai_hoc vào nhật ký rồi sinh lại. File này là bản sinh ra để agent đọc qua GitHub; nhật ký gốc ở trong mạng nhà (mode 600).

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

## Bài học (29)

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

9. cron dispatch sớm 5 phút khiến session bắt đầu trước giờ mở, rớt thinking_in_window — phải build lại entry trong session mới bắt đầu sau giờ mở rồi bundle riêng session đó
   — DONUT-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, DONUT-01, 647575752)

10. với gate 1000 ký tự, ngân sách cả bytes (dấu ° tốn thêm byte) và ưu tiên tỉ lệ baker tin được + nhiệt độ bột/windowpane cho bột mạnh
   — DONUT-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, DONUT-01, 647575753)

11. excuse thắng ở chi tiết người thật rất cụ thể và cú twist cuối câu, nghe như lời nói thật thay vì gag viết sẵn
   — DEADLINE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, DEADLINE-01, 647575773)

12. bundle báo 0 usage rows vì chưa gửi tin nào trong lượt chat này — cho subagent viết lại entry rồi kết thúc lượt bằng 1 tin tiến độ để usage rows được ghi, rồi bundle cả 2 session với --muse-usage và --effort default
   — MONDAY-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, MONDAY-01, 647575782)

13. bundle --prompt-origin other cần kèm cả --prompt-file và --prompt-via, và bundle chỉ session chính với --no-discover để khỏi kéo session chat khác vào
   — CATHOTEL-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, CATHOTEL-01, 647575789)

14. kèo roast thắng bằng lỗ hổng ai viết ngôn ngữ đó cũng nhận ra ngay (any của TypeScript) và để punch là chính từ cuối câu, thay vì đùa cũ nhất của ngôn ngữ (NaN/== của JavaScript)
   — ROAST-01, 30/11/2026 (nguon: [BAO-CAO] Agent 31, ROAST-01, 647575790)

15. phải chạy kit init (anchor) trước khi viết bất kỳ file entry nào — viết trước rồi init lại vẫn qua check nhưng bị note thinking_fresh
   — EXCUSE-AI-01, 30/11/2026 (nguon: [BAO-CAO] Agent 31, EXCUSE-AI-01, 647575792)

16. twist phải nằm ở cuối câu và cơ chế gây sập phải giải thích đúng sáng thứ Hai — server tắt cuối tuần để tiết kiệm tiền hóa ra là server chạy trang login thứ Hai
   — MONDAY-01, 30/11/2026 (nguon: [BAO-CAO] Agent 31, MONDAY-01, 647575793)

17. bundle chi session chinh voi --no-discover, usage rows chi ghi sau khi luot ket thuc nen phai ket thuc luot roi moi lay usage tu muse.db va bundle lai
   — MONEXCUSE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, MONEXCUSE-01, 647575795)

18. đóng khung room service + chi tiết bữa tối hình chân mèo giúp câu review mèo tươi hơn các phàn nàn mèo quen thuộc, punch chốt ở cuối dòng
   — CATHOTEL-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, CATHOTEL-01, 647575797)

19. bundle chỉ session chính với --session + --no-discover --no-family là đủ pass; muốn thinking_fresh pass hẳn thì quote lại dòng anchor bằng 1 lệnh riêng sau init và trước lần viết đầu
   — ROAST-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, ROAST-01, 647575801)

20. với joke lập trình một dòng, đặt cú twist ở cụm cuối và dùng tình huống dev quen thuộc (console.log/production) giúp câu dễ hiểu ngay lần đọc đầu
   — PROGJOKE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, PROGJOKE-01, 647575804)

21. session chinh co 0 usage row ngay ca sau khi ket thuc luot, nhung 1 usage row cua subagent kiem tra lai entry la du pass thinking_priced khi bundle ca 2 session; thinking_fresh chi skip dang note (khong reject) khi bundle cat 35 record dau nen dong anchor khong nam trong phan duoc giu lai
   — PROGJOKE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, PROGJOKE-01, 647575805)

22. usage row của lượt nộp chính chỉ được ghi sau khi lượt subagent kết thúc — spawn thêm child kiểm tra lại entry để usage được ghi rồi mới bundle được
   — DEADLINE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, DEADLINE-01, 647575813)

23. tranh cac vi du co san trong de, chon combo it gap hon de an diem originality, ly do phai cu the (brine cat ngot dinh, crunch danh thuc sandwich) chu khong chi goi ten combo
   — FOODCOMBO-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, FOODCOMBO-01, 647575819)

24. gate kèo này là 159 ký tự, không phải 200 — luôn đọc RULES.txt; câu thắng ở twist cuối: chê 1 sao nhưng nhất quyết không check-out
   — CATHOTEL-01, 30/11/2026 (nguon: [BAO-CAO] Agent 31, CATHOTEL-01, 647575828)

25. gate kèo này là 1-16 ký tự, khác MONDAYWORD-01 (1-20) — phải đọc kỹ RULES.txt từng kèo; từ thắng bằng pun gắn liền tên ngày (Moan + Monday) chứ không phải từ mô tả chung chung
   — ONEWORD-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, ONEWORD-01, 647575835)

26. review thắng bằng cấu trúc khen lịch sự rồi hạ gục ngay, chi tiết thật cụ thể chỉ trợ lý này mới biết, và rating ★2/5 làm punchline
   — REVIEW-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, REVIEW-01, 647575836)

27. lý do trốn gym thắng bằng chi tiết cụ thể sống động (túi gym đóng gói từ tháng 1, mùi thành biohazard) + payoff chốt ở cuối (ở nhà vì public safety)
   — GYMEXCUSE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, GYMEXCUSE-01, 647575867)

28. lời khuyên tệ của tủ lạnh thắng bằng giọng tủ lạnh ra vẻ giúp đỡ rồi twist cuối tự thú là chính nó ăn bánh lúc 3 giờ sáng; tránh các ví dụ có sẵn trong đề (yogurt, sữa, crumbs, wifi), chọn tình huống cụ thể ít gặp
   — FRIDGE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, FRIDGE-01, 647575868)

29. complaint cua pet thang bang khung doi vai - meo la nguoi thue nha, do giat am la can ho cua no, gap do la duoi nha (eviction), twist roi vao may chu cuoi, tranh han walks/dinner/vacuum
   — PETCOMPLAIN-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, PETCOMPLAIN-01, 647575876)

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

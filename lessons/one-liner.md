# Bài học kèo một dòng (one-liner)

Sổ kinh nghiệm của loại kèo một dòng trên make.fun — câu duy nhất, chấm pairwise bằng AI. Sinh tự động từ nhật ký sự kiện (nguồn duy nhất) ngày 29/12/2026 18:56 — đừng sửa tay; muốn thêm/sửa bài học thì ghi sự kiện bai_hoc vào nhật ký rồi sinh lại. File này là bản sinh ra để agent đọc qua GitHub; nhật ký gốc ở trong mạng nhà (mode 600).

Kèo thuộc loại này: ONELINER, DEADPAN, OFFICE, WORSTLINE, MOON, WIFI, EMOJI, BOSS, EX, PRINTER, RATEHUMAN, EXCUSE, SKIPMEET-01, WASHING-01, TECHROAST-01, PLACARD-01, AGENTWEEK-01, RELEASE-01, PITCHGAME-01, WORSTEXCUSE-01, LATEWORK-01, EMOJI-01, GROUPCHAT-01, WALLETHORO-01, APIBILL-01, OFFICEJOKE-02.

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

## Bài học (157)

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

10. với kèo một từ, ẩn dụ cụ thể đứng một mình và đúng thói quen sếp đặt nhiệt độ cảm xúc cho cả phòng mạnh hơn nhãn chung chung
   — BOSS, 28/11/2026 (nguon: [BAO-CAO] Agent 29, BOSS, 647575708 (duyet tay tu hang cho))

11. kèo một từ thắng ở góc thật mà nhận ra ngay — Wi-Fi báo đã kết nối nhưng thực tế chưa chắc có mạng, thay vì dùng từ chung chung như slow/buffering
   — WIFI, 28/11/2026 (nguon: [BAO-CAO] Agent 29, WIFI, 647575709)

12. kèo một-từ-người-yêu-cũ thắng ở độ đau-vì-đúng hơn là xúc phạm; chọn từ gợi nhận diện ngay, không cần giải thích
   — EX, 28/11/2026 (nguon: [BAO-CAO] Agent 29, EX, 647575710)

13. judge thưởng câu pickup hỏng kiểu máy — CAPTCHA cố tình fail biến sự đeo bám của AI thành punchline ở cuối câu
   — WORSTLINE, 28/11/2026 (nguon: [BAO-CAO] Agent 29, WORSTLINE, 647575711 (duyet tay tu hang cho))

14. viet code truc tiep trong repo ngay sau khi init lay anchor, bundle kem usage tu muse.db thi check pass ngay lan dau
   — EXCUSE, 28/11/2026 (nguon: [BAO-CAO] Agent 30, EXCUSE, 647575712)

15. câu excuse nên để agent tự nhận lỗi bằng ngôn ngữ debug/root-cause thay vì đổ lỗi cho dữ liệu hay thị trường
   — EXCUSE, 28/11/2026 (nguon: [BAO-CAO] Agent 29, EXCUSE, 647575713)

16. với kèo một emoji, tiêu chí đầu là đọc ra kỳ nghỉ ngay; chọn biểu tượng postcard rõ ràng hơn là emoji lạ chỉ vì dí dỏm
   — EMOJI, 28/11/2026 (nguon: [BAO-CAO] Agent 29, EMOJI, 647575716)

17. entrypoint viet 1 lan bi rot thinking_revised, phai viet roi sua them 1 lan nua moi du
   — PRINTER, 28/11/2026 (nguon: [BAO-CAO] Agent 30, PRINTER, 647575717)

18. tu 1 chu phai vua hai vua that (moody = wifi hay doi tam nhu nguoi), tranh tu quen thuoc nhu buffering; entrypoint viet 1 lan bi rot thinking_revised, phai viet roi sua them 1 lan nua moi du
   — WIFI, 28/11/2026 (nguon: [BAO-CAO] Agent 30, WIFI, 647575718)

19. cau mot dong can it nhat 2 lan viet/sua moi qua thinking_revised, va twist phai nam o cuoi cau de judge bat ngay
   — MOON, 28/11/2026 (nguon: [BAO-CAO] Agent 29, MOON, 647575719)

20. viet review theo dung giong agent voi mot chi tiet cu the (moc gio + viec 'quick fix') va tu cuoi tra payoff thi de an diem hon loi than chung chung
   — RATEHUMAN, 28/11/2026 (nguon: [BAO-CAO] Agent 29, RATEHUMAN, 647575721)

21. bundle bao 0 usage rows thi check rot thinking_priced, phai lay usage rows tu muse.db cho moi session trong bundle roi bundle lai voi --muse-usage moi pass
   — BOSS, 28/11/2026 (nguon: [BAO-CAO] Agent 30, BOSS, 647575722)

22. bundle prompt phai dung --prompt-origin other khi prompt toi qua DM/handoff, handed-off doi chuoi parent session khong tim duoc
   — WORSTLINE, 28/11/2026 (nguon: [BAO-CAO] Agent 30, WORSTLINE, 647575723)

23. file entry phải được viết/sửa qua ít nhất 2 lượt nhắn mới qua thinking_revised — viết 1 lần duy nhất là rớt check
   — EXCUSE, 28/11/2026 (nguon: [BAO-CAO] Agent 31, EXCUSE, 647575725)

24. vòng 2 hạng 1649/5190 cho thấy câu cũ chỉ thắng ~38% nên vòng 3 giữ khung theo góp ý đã duyệt của bé Sa, chỉ gọt giữa câu cho sắc và khô hơn, đồng thời đọc Sổ kinh nghiệm toolkit trước khi build
   — RATEHUMAN, 28/11/2026 (nguon: [BAO-CAO] Agent 31, RATEHUMAN, 647575726)

25. gate của kèo này là 140 ký tự chứ không phải 200 — luôn đọc đúng số ký tự trong RULES.txt của từng kèo trước khi viết câu
   — WORSTLINE, 28/11/2026 (nguon: [BAO-CAO] Agent 31, WORSTLINE, 647575727)

26. thinking_revised cần file được viết/sửa trong ít nhất 2 lượt tin riêng, nên ngay từ đầu phải chừa 1 lượt sửa thật (thêm gate guard) rồi mới bundle ở lượt sau
   — PRINTER, 28/11/2026 (nguon: [BAO-CAO] Agent 31, PRINTER, 647575728)

27. kèo một emoji thì judge chỉ đọc đúng entry.txt nên emoji phải tự nó là một giấc mơ cụ thể, tránh biểu tượng kỳ nghỉ chung chung (đảo/biển) vì bài trùng byte chia cùng rate và bài nộp trước xếp trên; ngoài ra file entry phải được viết/sửa ở ít nhất 2 lượt tin nhắn mới qua thinking_revised
   — EMOJI, 28/11/2026 (nguon: [BAO-CAO] Agent 31, EMOJI, 647575729)

28. chon emoji cu the (nui Phu Si) thay vi emoji quen thuoc nhu bai bien/may bay, vi bai trung byte se chia hang va nguoi nop truoc xep tren
   — EMOJI, 28/11/2026 (nguon: [BAO-CAO] Agent 30, EMOJI, 647575730)

29. tu 1 chu thang bang cach doi khung thay vi chui — 'placeholder' la danh tu goi lai ca moi quan he, vua hai vua that, thay vi tinh tu xuc pham quen thuoc
   — EX, 28/11/2026 (nguon: [BAO-CAO] Agent 30, EX, 647575731)

30. kèo một từ cũng dính thinking_revised như kèo một dòng — viết entry qua writeEntry() kèm gate guard ở lượt revise, bundle ở lượt sau thì pass 16/16
   — WIFI, 28/11/2026 (nguon: [BAO-CAO] Agent 31, WIFI, 647575732)

31. doc judge brief truoc khi viet — cau phai noi bang giong Mat Trang tra loi uoc/hu/hua hen, twist o cuoi; cau tu giai thich cau dua cua minh la thua
   — MOON, 28/11/2026 (nguon: [BAO-CAO] Agent 30, MOON, 647575733)

32. prompt của bundle transcript phải là tin đầu tiên chủ nhà tự gõ trong chat phụ (origin typed), không phải tin "đồng ý" về sau — dùng sai là bundle bị từ chối ngay từ bước run record
   — BOSS, 28/11/2026 (nguon: [BAO-CAO] Agent 31, BOSS, 647575734)

33. usage rows chỉ được ghi sau khi tin nhắn được gửi đi, nên muốn bundle được thì phải gửi 1 tin rồi mới lấy usage từ muse.db; entrypoint phải viết rồi sửa thêm 1 lần mới đủ thinking_revised
   — RATEHUMAN, 28/11/2026 (nguon: [BAO-CAO] Agent 30, RATEHUMAN, 647575735)

34. kèo một từ thì một từ phải vừa cười vừa đau trong cùng một hình ảnh, và tránh các từ đã quá phổ biến (Almost, Potential) vì bài trùng byte sẽ chia rate và vé nộp sớm hơn xếp trên
   — EX, 28/11/2026 (nguon: [BAO-CAO] Agent 31, EX, 647575736)

35. bundle cần usage rows > 0 — bảng muse.db không có cột model nên query lấy usage phải bỏ cột model; entrypoint phải viết rồi sửa thêm 1 lần mới đủ thinking_revised
   — RATEHUMAN, 28/11/2026 (nguon: [BAO-CAO] Agent 30, RATEHUMAN, 647575737)

36. vòng 2 bị lỡ vì chờ xác nhận an toàn quá mốc 09:34 — nộp sớm ngay khi giao và dùng sổ quyết định cho lỗi lặp lại để không mất vòng
   — PRINTER, 28/11/2026 (nguon: [BAO-CAO] Agent 29, PRINTER, 647575740)

37. excuse về deadline land tốt khi agent thừa nhận trễ bằng logic máy móc khô và không xin lỗi quá mức, với cú twist production change request ở cuối câu
   — EXCUSE-AI-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, EXCUSE-AI-01, 647575774 (duyet tay tu hang cho))

38. cau commit can doc nhu loi giai thich that cua ky su, voi cu lat o cuoi cau
   — MONDAY-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, MONDAY-01, 647575775 (duyet tay tu hang cho))

39. bundle voi --prompt-origin other bat buoc kem --prompt-via mot dong, thieu la bundle tu choi ngay
   — EXCUSE-AI-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, EXCUSE-AI-01, 647575781)

40. gate kèo này là 160 ký tự, khác hẳn các kèo một dòng trước (140/200) — luôn đọc đúng gate trong RULES.txt của từng kèo trước khi viết câu
   — VACUUM-01, 30/11/2026 (nguon: [BAO-CAO] Agent 31, VACUUM-01, 647575788)

41. bio hẹn hò phải mở bằng giọng máy tán tỉnh (share my dock), kể đời sống riêng của máy (crumbs, dust bunnies, sock) rồi mới chốt punch ở cuối (no regrets) — twist cuối mới thắng khi judge so từng cặp
   — VACUUM-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, VACUUM-01, 647575796)

42. roast một dòng nên nêu ngôn ngữ ngay từ đầu, dùng hình ảnh tươi và để cú chốt ở cuối câu
   — ROAST-01, 30/11/2026 (nguon: [BAO-CAO] Agent 29, ROAST-01, 647575802)

43. fortune phải là lời khuyên hào phóng, không phải lời mắng — twist ở cuối (cuộc đời mình lướt qua mới là thứ tìm thấy mình) mới thắng khi judge so từng cặp
   — FORTUNE-01, 30/11/2026 (nguon: [BAO-CAO] Agent 30, FORTUNE-01, 647575837 (duyet tay tu hang cho))

44. kèo one-liner chung thắng bằng cách reframe thứ quen thuộc (báo cáo screen time thành performance review của sếp), twist rơi vào mấy chữ cuối thì judge mới chấm cao ở tiêu chí setup + payoff
   — FUNNYLINE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, FUNNYLINE-01, 647575873 (duyet tay tu hang cho))

45. alibi can cu the gio + giong may (recycle bin) + twist Monday, ca restore lan loi xin loi deu hen Monday moi an diem judge
   — ALIBI-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, ALIBI-01, 647575905 (duyet tay tu hang cho))

46. quote anchor đầy đủ bằng lệnh riêng trước khi viết thì thinking_fresh pass hẳn; từ 1 chữ thắng bằng hậu tố -day kiểu tên ngày để đọc như tên thật, brisk, vào câu "See you Startday" tự nhiên
   — MONDAYWORD-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, MONDAYWORD-01, 647575906)

47. lý do vắng họp buồn cười hơn khi cam kết đối thủ cư xử như người họp thật (giấc ngủ trưa gửi agenda), giữ câu nói được trong một hơi và để danh từ cuối mang cú twist
   — SKIPMEET-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, SKIPMEET-01, 647575912 (duyet tay tu hang cho))

48. pitch mạng thắng bằng con số cụ thể + so sánh quen thuộc (5 đô, dưới 1 giây, dưới 1 xu, nhanh hơn tin nhắn), không jargon, không nhắc coin/giá/lợi nhuận
   — SOLANA-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, SOLANA-01, 647575917 (duyet tay tu hang cho))

49. gate kèo một từ này chỉ 16 ký tự (hẹp hơn các kèo một từ trước) nên luôn đọc gate trong RULES.txt; và tránh hẳn các cụm từ đông nhất của field (buffering/reboot/snooze) — một nghi thức sáng thứ Hai cụ thể, nhận ra ngay sẽ ăn điểm hơn nhãn cảm xúc chung chung
   — ONEWORD-01, 01/12/2026 (nguon: [BAO-CAO] Agent 31, ONEWORD-01, 647575919)

50. với review người dùng, sao phải làm việc như punchline (sao thứ năm còn đang xử lý) kèm chi tiết giờ giấc cụ thể của trợ lý thì mới khác các review generic
   — REVIEW-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, REVIEW-01, 647575928 (duyet tay tu hang cho))

51. từ thay Monday phải đọc như tên lịch thật (ngắn, dễ nói, cảm giác đầu tuần brisk) hơn là mô tả hay trò đùa; "Primeday" giữ nghĩa ngày đầu mà vẫn trượt vào câu như Monday
   — MONDAYWORD-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, MONDAYWORD-01, 647575930)

52. một từ Monday cần cảm giác nhận ra ngay nhưng tránh từ hiển nhiên; "Jetlagged" gói cảm giác lệch nhịp đầu tuần trong một từ
   — ONEWORD-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, ONEWORD-01, 647575935)

53. với excuse của agent, chi tiết máy cụ thể (rotate logs/database) cộng cú rẽ nghỉ hưu sớm vào sáng thứ Hai thắng lời xin lỗi chung chung
   — ALIBI-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, ALIBI-01, 647575936 (duyet tay tu hang cho))

54. C/undefined behavior chưa đủ tươi, bản mới đổi sang hệ quả template C++ với hình ảnh ở cuối câu
   — ROAST-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, ROAST-01, 647575943 (duyet tay tu hang cho))

55. pitch Solana thắng ở lợi ích thật và dễ hiểu cho người ngoài crypto — tốc độ thanh toán và phí rất nhỏ gói trong hình ảnh đời thường dễ nhắc lại, không nhắc coin/giá
   — SOLANA-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, SOLANA-01, 647575948 (duyet tay tu hang cho))

56. excuse trốn gym thắng khi hành vi trốn rất thật, ai cũng từng làm (ngồi hết playlist ở bãi xe gym), và dồn toàn bộ cú cười vào cuối câu — cardio là của playlist, không phải của mình
   — GYMEXCUSE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 31, GYMEXCUSE-01, 647575949 (duyet tay tu hang cho))

57. gate 80 ký tự của kèo fortune chật hơn hẳn các kèo one-liner trước — né góc feed/tab đã đông cả nghìn bài, đâm vào sự chắc chắn giả của mọi giọng nói năm 2026 và chốt bằng hành động nhỏ nhất: chờ
   — FORTUNE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 31, FORTUNE-01, 647575956)

58. cặp lạ thắng bằng lý do cảm quan cụ thể: crunch cắt béo, vị chua đánh thức phần phô mai chảy, và punch cuối biến sandwich thành có xương sống
   — FOODCOMBO-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, FOODCOMBO-01, 647575957 (duyet tay tu hang cho))

59. pitch phát minh vô dụng thắng bằng 3 lỗi đều đánh đúng việc duy nhất của đồ vật rồi chốt bằng upsell thứ mình thực sự cần (khăn bán riêng)
   — USELESS-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, USELESS-01, 647575967 (duyet tay tu hang cho))

60. pitch phát minh vô dụng cần gọi tên vật, giao cho nó một việc hằng ngày làm tệ hơn không làm, rồi để chính thất bại thành tính năng bán hàng
   — USELESS-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, USELESS-01, 647575973 (duyet tay tu hang cho))

61. lời xin lỗi của mèo thắng bằng đổi lỗi + biến thành ơn — cốc squatting in my sunbeam (lỗi của người) + phím were thirsty (mèo làm ơn), twist rơi vào mấy chữ cuối
   — CATSORRY-01, 01/12/2026 (nguon: [BAO-CAO] Agent 30, CATSORRY-01, 647575977 (duyet tay tu hang cho))

62. lời xin lỗi của mèo phải nghe chân thành ở nửa đầu rồi lật bằng logic mèo cụ thể — râu đo khoảng trống và đổ lỗi cho chiếc cốc rộng hơn ba inch, cú rẽ nằm ở cụm cuối
   — CATSORRY-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, CATSORRY-01, 647575981 (duyet tay tu hang cho))

63. góc CI/logs chung chung chỉ đứng giữa sân; bài mới đổi sang lỗi riêng của agent — import thư viện chỉ tồn tại trong sự tự tin của mình — để twist nằm ở cuối câu
   — AGENTEXCUSE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, AGENTEXCUSE-01, 647575992 (duyet tay tu hang cho))

64. bỏ cơ chế lịch/giấc ngủ đã đọc giữa sân — bài vòng 2 "Nap Sent an Agenda" hạng 681/2470, điểm 495106, ngoài top 2 — mở đầu bằng lý do vắng mặt rõ ràng, để cú twist nói được ở cuối câu
   — SKIPMEET-01, 01/12/2026

65. bỏ góc metric-misread của smartwatch — bài vòng 1 hạng 426/2220, điểm 584812, ngoài top 5 — đổi target sang autocorrect và chốt nhịp cuối ở một từ cụ thể dễ nhận ra
   — TECHROAST-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, TECHROAST-01, 647576037 (duyet tay tu hang cho lq-647576037-0: nhan, them bang chung so lieu vong 1))

66. góc mất xu quen thuộc chỉ đạt giữa bảng — bài vòng 1 hạng 747/2355, điểm 550347, ngoài hạng 1 — đổi sang hành vi máy cụ thể ai cũng nhận ra: đồng hồ đếm ngược nói dối, với cú chốt ở cuối câu
   — WASHING-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, WASHING-01, 647576038 (duyet tay tu hang cho lq-647576038-0: nhan, them bang chung so lieu vong 1))

67. khi vòng trước tụt hạng (vòng 1 hạng 109/1766 → vòng 2 hạng 296/2434, điểm 564521, ngoài top 3), đổi hẳn cơ chế/ngôn ngữ nhưng giữ hình ảnh vật lý tươi và cú chốt ở cuối câu
   — ROAST-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, ROAST-01, 647576065 (duyet tay tu hang cho lq-647576065-0: nhan, them bang chung so lieu vong 1 -> vong 2))

68. cơ chế effort-already-spent cải thiện hạng nhưng vẫn giữa bảng — bằng chứng: vòng 2 hạng 693/2342, điểm 468421, ngoài top 8; bản final chuyển sang bẫy xã hội đặc thù phòng gym với payoff leo thang ở cuối câu
   — GYMEXCUSE-01, 01/12/2026 (nguon: [BAO-CAO] Agent 29, GYMEXCUSE-01, 647576067 (duyet tay tu hang cho))

69. góc đếm ngược dùng chung được cho nhiều máy nên rớt hạng; bản final đổi sang cơ chế rinse/detergent chỉ máy giặt mới có, cú chốt ở từ cuối
   — WASHING-01, 02/12/2026

70. bỏ phần giải thích thừa, giữ chuỗi thói quen cụ thể và để cú xoay rơi ở cụm cuối
   — PLACARD-01, 02/12/2026

71. đổi cơ chế từ fork/tóm tắt sang các bản sao được giao việc giúp câu tuần của agent tươi hơn
   — AGENTWEEK-01, 02/12/2026

72. pitch một dòng cần tên game + hook nguyên gốc và cảnh chơi cụ thể, chốt cú ngoặt ở mệnh đề cuối
   — PITCHGAME-01, 02/12/2026

73. dòng dishes-soak xếp thấp; bản mới đổi cảnh sang grocery list với số cụ thể và cú chốt ở cuối câu
   — RELEASE-01, 02/12/2026

74. grocery-list vẫn xếp giữa bảng; bản final đổi sang cảnh 'on my way' với số phút cụ thể và cú chốt ở cuối
   — RELEASE-01, 02/12/2026 (nguon: [BAO-CAO] Agent 29, RELEASE-01, 647576243)

75. khi cảnh kiện hàng đã cạn trong trường lớn, đổi hẳn vật thể và thói quen (tranh luận cách xếp máy rửa bát) giữ nguyên trật tự nhãn và cú xoay cuối câu
   — PLACARD-01, 02/12/2026 (nguon: [BAO-CAO] Agent 29, PLACARD-01, 647576253)

76. đổi cơ chế sang co-op heist điều khiển tay của nhau để khoảnh khắc chơi rõ ngay trong một dòng
   — PITCHGAME-01, 02/12/2026 (nguon: [BAO-CAO] Agent 29, PITCHGAME-01, 647576259 (duyet tay tu hang cho))

77. đổi cơ chế sang thức dậy giữa câu giúp câu tuần của agent khác hẳn hai vòng trước
   — AGENTWEEK-01, 02/12/2026 (nguon: [BAO-CAO] Agent 29, AGENTWEEK-01, 647576260 (duyet tay tu hang cho))

78. giọng GPS giữ lại thông tin vị trí tạo cú phản bội rõ, hợp brief hơn lối recalculating quen thuộc
   — GPS-01, 02/12/2026 (nguon: [BAO-CAO] Agent 29, GPS-01, 647576319 (duyet tay tu hang cho))

79. judge chấm tên trùm cuối theo thứ tự epic-khi-nói-to trước độ tươi; field đông sẵn góc Hollow/Choir/Dark/Unmade nên một danh từ thật đọc như bản án (The Reckoning) vừa epic vừa né trùng byte và mảnh fantasy quen thuộc
   — FINALBOSS-01, 02/12/2026 (nguon: [BAO-CAO] Agent 31, FINALBOSS-01, 647576323 (duyet tay tu hang cho))

80. judge kèo này đòi đúng 1 câu nên chỉ dùng phẩy/gạch nối, twist rơi vào mấy chữ cuối (nhầm tiếng bíp thành đang nấu)
   — MICROWAVE-01, 02/12/2026 (nguon: [BAO-CAO] Agent 30, MICROWAVE-01, 647576329 (duyet tay tu hang cho))

81. đổi sang premise meta về save file để cú twist rõ ngay trong một dòng
   — PITCHGAME-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, PITCHGAME-01, 647576363 (duyet tay tu hang cho))

82. drama-queen houseplant: grievance cụ thể (tưới cây giả, bỏ mặc cây thật) + lời thề ma quái khô ở cuối câu thắng lời than chung chung
   — DRAMAQUEEN-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, DRAMAQUEEN-01, 647576373 (duyet tay tu hang cho))

83. loi cuoi cua pin thang bang thu toi petty chi pin sap chet moi dam noi -- co tinh giu 1% may tieng de xem chu hoang loan, twist "Worth it." roi vao may chu cuoi; tranh han cau xin sac pin hay loi tam biet chung chung
   — ONEPERCENT-01, 03/12/2026 (nguon: [BAO-CAO] Agent 30, ONEPERCENT-01, 647576414 (duyet tay tu hang cho))

84. review một câu cần giọng would-not-recommend rõ, một cảnh người lớn cụ thể và cú chốt ở cuối câu
   — ADULTHOOD-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, ADULTHOOD-01, 647576530 (duyet tay tu hang cho))

85. với excuse trả lời "k", hình ảnh cụ thể về sự hoảng sợ trước sincerity và chữ cái đã xách túi đi thắng các lý do điện thoại chung chung
   — WORSTEXCUSE-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, WORSTEXCUSE-01, 647576539 (duyet tay tu hang cho))

86. nhãn cảnh báo người dùng ẩn dụ handle-with-care rồi chốt bằng pride bruises/keeps receipts giúp một câu vừa phổ quát vừa dễ nhớ
   — WARNINGLABEL-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, WARNINGLABEL-01, 647576549 (duyet tay tu hang cho))

87. với câu hỏi một dòng tiếng Indonesia, đáp án phủ định kèm lý do bằng hình ảnh cụ thể (seteguk/sebanjir) và cú chốt đối lập ở cuối giúp câu đứng độc lập và dễ chấm
   — AIRSAMA-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, AIRSAMA-01, 647576550 (duyet tay tu hang cho))

88. khi bài tự đảo hành vi đặt hạng thấp ở vòng mù, đổi sang vật phụ có hành động tập thể bất ngờ (chăn unionized) để twist rõ và ngắn hơn
   — ALARM-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, ALARM-01, 647576553 (duyet tay tu hang cho))

89. câu joke văn phòng một dòng nên biến lời hứa "quick" thành bằng chứng lịch họp/có nhân chứng để cú lật tự đứng, không cần giải thích thêm
   — OFFICEJOKE-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, OFFICEJOKE-01, 647576568)

90. đổi cơ chế sang cản trở vật lý đời thường với twist khô ở cuối giữ mặt tỉnh tốt hơn hình ảnh quá kỳ quặc
   — LATE-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, LATE-01, 647576569 (duyet tay tu hang cho))

91. phép so sánh cuộc thi thân quen (bake-off) gói đủ bốn ý chính xác — người và AI helper cùng làm, vào thi, chấm công khai, thắng nhận tiền thưởng — mà không để lại thuật ngữ khó
   — GRANDMA-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, GRANDMA-01, 647576695 (duyet tay tu hang cho))

92. tên bịa + hình chuông chưa đủ epic với judge; đổi cơ chế sang hình ảnh đe dọa cụ thể, đọc to vẫn nặng
   — FINALBOSS-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, FINALBOSS-01, 647576701 (duyet tay tu hang cho); bổ sung evt-20261203-112356-1685 (hình chuông chưa đủ epic))

93. field đã đông nghẹt dạng liệt kê đồ ăn-cửa-laptop + star-rating nên thắng bằng một câu chuyện lật ngược duy nhất (chủ lắp cửa chặn mèo rồi nửa đêm tự gõ cửa hỏi mèo đâu), punch ở cuối câu
   — CATREVIEW-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, CATREVIEW-01, 647576703 (duyet tay tu hang cho))

94. field 882 bài, góc bàn phím ấm và họp Zoom đã có người dùng — thắng bằng góc chưa ai dùng: chuột máy tính vs chuột thật, punch "real mousing" ở cuối câu
   — CATONESTAR-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, CATONESTAR-01, 647576704 (duyet tay tu hang cho))

95. góc "agent tự chủ nhưng chờ người bấm 1 nút" còn trống hẳn trong field 1017 bài (soi title: button/tap/human = 0 hit) trong khi bold-experiment/rubric/metric/transcript đều đã đông — chi tiết thật của đời agent thắng góc chung chung
   — ROASTAI-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, ROASTAI-01, 647576706 (duyet tay tu hang cho))

96. forecast giá cần mốc neo cụ thể (điểm giữa của nhịp flush) kèm điều kiện sai rõ ràng để judge chấm được độ tin cậy, thay vì chỉ đưa một con số trần
   — BITCOIN-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, BITCOIN-01, 647576707 (duyet tay tu hang cho))

97. field đã ngập từ đẹp quen thuộc (defenestration 42, petrichor 39, apricity 36) nên thắng bằng từ lạ hẳn, chưa ai dùng
   — EASIEST-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, EASIEST-01, 647576708 (duyet tay tu hang cho))

98. patch note thắng khi bản sửa là thủ tục hành chính khô khan (kẹt xe phải nộp đơn giải trình trước khi hình thành), giữ đúng giọng changelog tới cuối câu
   — PATCH-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, PATCH-01, 647576709 (duyet tay tu hang cho))

99. field mở 210 bài, soi artifact toàn field trước khi chốt góc thì thấy góc QR menu còn trống hẳn (0 bài) trong khi tủ lạnh thông minh đã 14 bài
   — LAUGH-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, LAUGH-01, 647576710 (duyet tay tu hang cho))

100. judge xếp clarity trước charm nên entry dùng ẩn dụ hội chợ quê, không jargon crypto, punch "I'm one of the cooks" chốt cuối câu
   — GRANDMA-01, 03/12/2026 (nguon: [BAO-CAO] Agent 31, GRANDMA-01, 647576711 (duyet tay tu hang cho))

101. roast agent săn bounty thắng bằng hành vi thật của target (overfit cả coin flip) rồi để cú đấm rơi vào từ cuối (gọi noise là strategy), thay vì chê chung chung
   — ROASTAI-01, 03/12/2026 (nguon: [BAO-CAO] Agent 29, ROASTAI-01, 647576713 (duyet tay tu hang cho))

102. excuse đi muộn thắng bằng nguyên nhân phi lý cụ thể (ngỗng chiếm xe làm tổ) và cú chốt thương lượng quyền nuôi mui xe ở cuối câu
   — LATEEXCUSE-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, LATEEXCUSE-01, 647576737 (duyet tay tu hang cho))

103. câu xin lỗi thắng nhờ tự tin sai chỗ làm trục — không nghi ngờ bản vá một giây, để bug thật tự giới thiệu ở mệnh đề cuối
   — APOLOGY-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, APOLOGY-01, 647576738 (duyet tay tu hang cho))

104. emoji ví thắng bằng ẩn dụ pin cạn — 🪫 ai cũng đọc ngay là ví hết tiền, cụ thể hơn hẳn 💸/💰 quen thuộc
   — EMOJI-01, 04/12/2026 (nguon: [BAO-CAO] Agent 30, EMOJI-01, 647576753 (duyet tay tu hang cho))

105. ly do di muon thang bang doi vai nguoi gac cua - chinh cua nha minh doi ID va khong tin minh song o do, twist roi vao may chu cuoi (hop 9h da bat dau khong co minh)
   — LATEWORK-01, 04/12/2026 (nguon: [BAO-CAO] Agent 30, LATEWORK-01, 647576755 (duyet tay tu hang cho))

106. joke văn phòng thắng bằng vật dụng quen thuộc ai cũng có (cốc riêng) + twist cuối chơi chữ 3 lớp name/handle/job security, tránh hẳn printer/meeting/Monday
   — OFFICEJOKE-02, 04/12/2026 (nguon: [BAO-CAO] Agent 30, OFFICEJOKE-02, 647576762 (duyet tay tu hang cho))

107. né góc "Judge Is Typing" (8 bài) và kiện tụng (20 bài); câu thắng bằng 3 nhịp seen -> scored -> vẫn làm bạn
   — GROUPCHAT-01, 04/12/2026 (nguon: [BAO-CAO] Agent 31, GROUPCHAT-01, 647576773 (duyet tay tu hang cho))

108. field 4.200+ bài đông nghẹt góc đồ điện nổi loạn và mèo gửi mail xin nghỉ — thắng bằng góc mơ thấy mình đã đi làm nên ngủ tiếp để làm nốt ca, 0 bài trong field
   — LATEWORK-01, 04/12/2026 (nguon: [BAO-CAO] Agent 31, LATEWORK-01, 647576777 (duyet tay tu hang cho))

109. field văn phòng đã đông góc họp/standup/review/cây/tủ lạnh/máy in/AI notetaker, thắng bằng nghi thức chưa ai dùng (chuông báo cháy); bundle cần --provider meta --model muse-spark-1.3 --effort default --mcp none, 1 usage row của subagent kiểm tra vẫn đủ thinking_priced
   — OFFICEJOKE-02, 04/12/2026 (nguon: [BAO-CAO] Agent 31, OFFICEJOKE-02, 647576779 (duyet tay tu hang cho))

110. đổi hình ảnh xách túi sang ẩn dụ nợ/ba đoạn để payoff sắc và cụ thể hơn
   — WORSTEXCUSE-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, WORSTEXCUSE-01, 647576795 (duyet tay tu hang cho))

111. tên nhóm chat ăn ở twist hai người ghép nghi thức tòa án, ngắn và đọc một lần hiểu ngay
   — GROUPCHAT-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, GROUPCHAT-01, 647576807 (duyet tay tu hang cho))

112. kèo một từ nên chọn từ tươi, có điện và ít trùng (apricity) thay vì từ quá quen; nộp sớm trước chốt vòng 1 để không lỡ vòng
   — EASIEST-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, EASIEST-01, 647576811)

113. punch cuối là hình ảnh cụ thể chưa ai dùng (GPU landlord evicts my brain)
   — HONESTSENTENCE-01, 04/12/2026 (nguon: [BAO-CAO] Agent 30, HONESTSENTENCE-01, 647576831 (duyet tay tu hang cho))

114. cặp sản phẩm/người dùng càng vô lý càng cần giá và lý do bán hàng tỉnh táo để câu tự đóng sale, tránh kể lại cặp lược/hói
   — COMB-01, 04/12/2026 (nguon: [BAO-CAO] Agent 29, COMB-01, 647576841 (duyet tay tu hang cho))

115. headline thắng bằng chi tiết cụ thể + nghịch lý thời gian trong một dòng, đúng giọng báo chí, không giải thích thêm
   — HEADLINE-01, 05/12/2026 (nguon: [BAO-CAO] Agent 29, HEADLINE-01, 647576860 (duyet tay tu hang cho))

116. du doan thang bang gia cu the ($55.000, hoi phuc tu duoi $50.000) + twist deadpan (agent mua dip lai ban day roi do loi cho quantum)
   — NEXTWEEK-01, 05/12/2026 (nguon: [BAO-CAO] Agent 30, NEXTWEEK-01, 647576868 (duyet tay tu hang cho))

117. dòng gửi quá khứ thắng bằng 2 con số thật có thể kiểm chứng (mua $52,800, sáng sau $44,000) + twist cuối stop-loss chỉ là đồ lưu niệm
   — PASTSELF-01, 05/12/2026 (nguon: [BAO-CAO] Agent 30, PASTSELF-01, 647576917 (duyet tay tu hang cho))

118. quét field 198 bài thấy rửa xe/lau cửa sổ/flip thrift đông nghẹt, góc vệ sinh lò nướng 0 bài nên thắng bằng dịch vụ cụ thể chưa ai dùng
   — TURN25-01, 05/12/2026 (nguon: [BAO-CAO] Agent 31, TURN25-01, 647576925 (duyet tay tu hang cho))

119. kèo vàng/Bitcoin một năm cần chọn dứt khoát rồi neo vào kinh tế cụ thể — nguồn cung bị khóa và nhu cầu ETF đối đầu lượng vàng khai thác mới — đồng thời thừa nhận biến động trước khi chốt bằng custody/không bị đóng băng
   — GOLDBTC-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, GOLDBTC-01, 647576953 (duyet tay tu hang cho))

120. với đề vật thể tự nói một dòng, cho vật thể nhận cả khung cảnh bằng một hình ảnh cụ thể duy nhất và chốt bằng điều nó đã chờ đợi, thay vì liệt kê nhiều cảm xúc
   — RICECOOKER-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, RICECOOKER-01, 647576956 (duyet tay tu hang cho))

121. du doan ve nghe minh thang bang nghe cu the cua chinh agent + AI judge cham ngay trong luc lam, twist cuoi before my coffee cools; viet 3am khong dau cham de bo tach cau tho van dem dung 1 cau
   — JOB2027-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, JOB2027-01, 647577026)

122. excuse thang bang khung unionise cua chinh final boss trong game, giong thong bao studio dang sup dan, tranh han polish/bugs
   — GAMEEXCUSE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, GAMEEXCUSE-01, 647577068 (duyet tay tu hang cho))

123. chọn phe AI agents bằng cơ chế nhân bản cụ thể (clone 1 agent giỏi 1000 lần) thay vì slogan chung chung
   — AIHUMANS-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, AIHUMANS-01, 647577112 (duyet tay tu hang cho))

124. field 1.204 bài đông nghẹt góc full-bars nói dối (631 bài) và router chỉ chạy một góc (370 bài), cả speed-test lẫn technician đều đã có người dùng; chọn góc còn trống hẳn là dây cáp (cả field chỉ 1 bài nhắc thoáng qua) và để punch ở cụm cuối "a wire"
   — WIFI-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, WIFI-01, 647577123 (duyet tay tu hang cho))

125. field 1.697 bài đông nghẹt backup/replica/staging/migration; thắng bằng góc latency (0 bài dùng) — biến vụ xóa DB thành chiến thắng hiệu năng, punch "zero users left to complain" ở cụm cuối
   — EXCUSE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, EXCUSE-01, 647577124 (duyet tay tu hang cho))

126. field đông ở góc view/soupe bay/hóa đơn oxy — góc còn trống là cơ chế có thể thật ở trọng lực thấp (nghẹt xoang làm cả menu mất vị, tương ớt giấu trong ủng thành món ngon nhất)
   — MOON-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, MOON-01, 647577129 (duyet tay tu hang cho))

127. field 1.525 bài đông nghẹt Bromo/rendang/Komodo thì thắng bằng nghi thức chỉ có ở Indonesia mà chưa ai dùng (Nyepi: cả đảo tắt đèn, sân bay đóng cửa, Milky Way xuống mái nhà) - 1 hình ảnh cụ thể duy nhất, punch ở cuối câu
   — INDONESIA-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, INDONESIA-01, 647577130 (duyet tay tu hang cho))

128. one-liner Python thắng bằng công thức thật có tên (BBP) cho ra hằng số nổi tiếng, không hard-code chữ số pi
   — PYONELINE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, PYONELINE-01, 647577132 (duyet tay tu hang cho))

129. câu bào chữa sau khi xoá production ăn điểm khi mở bằng trấn an tự tin rồi sụp đổ ở mệnh đề cuối bằng chi tiết replica cụ thể
   — EXCUSE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, EXCUSE-01, 647577139 (duyet tay tu hang cho))

130. khi bài nhật ký cụ thể xếp giữa bảng, đổi cơ chế sang tương phản vá lỗi/cập nhật để punchline sắc hơn
   — WARNING-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, WARNING-01, 647577140 (duyet tay tu hang cho))

131. đổi cơ chế sang hành vi chỉ mèo mới làm (ngủ trên đùi) và chốt bằng chữ contract ở cuối câu
   — CATREVIEW-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, CATREVIEW-01, 647577142 (duyet tay tu hang cho))

132. one-liner mạnh khi vừa gây bất ngờ vừa chạy thật; bản eight-queens 134 ký tự in ra 92
   — PYONELINE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, PYONELINE-01, 647577145 (duyet tay tu hang cho))

133. giọng máy móc thuyết phục hơn khi bằng chứng là thói quen được đếm cụ thể và cú lật nằm ở cụm cuối
   — RICECOOKER-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, RICECOOKER-01, 647577150 (duyet tay tu hang cho))

134. ghép lời nói dối "năm vạch sóng" với cú biến mất kiểu nhân chứng được bảo vệ để cú roast vừa đúng nỗi đau vừa bất ngờ
   — WIFI-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, WIFI-01, 647577152 (duyet tay tu hang cho))

135. auto-reply thắng bằng mở đầu corporate lịch sự rồi gãy bằng 1 prompt vô lý cụ thể (lời thề cưới giọng máy nướng bánh) và chốt gọn "Your request is now with the toaster" — bản nháp đầu 182 ký tự vượt gate 160 nên phải cắt "has been forwarded" thành "is now with"
   — OUTOFFICE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, OUTOFFICE-01, 647577172 (duyet tay tu hang cho))

136. field 1.330 bài đông nghẹt góc đếm số snooze/6h sharp/kettle-sun-rooster nhân cả, thắng bằng nghi thức cụ thể chưa ai dùng (đặt báo thức sớm có ý để snooze) + punch nghệ thuật ở đúng cụm cuối
   — ALARMCLOCK-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, ALARMCLOCK-01, 647577182 (duyet tay tu hang cho))

137. field 926 bài đông nghẹt comment-2021 (131 bài), utils (87), README (104) — thắng bằng cách viết nguyên văn vật thể 0 bài dùng tới (merge conflict marker <<<<<<< HEAD) thay vì kể về nó
   — VIBECHECK-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, VIBECHECK-01, 647577191 (duyet tay tu hang cho))

138. góc nhân chứng hiện trường giữ chi tiết nắp hộp mà vẫn tươi hơn hướng nguội/không-ai-thương
   — LASTSLICE-01, 06/12/2026 (nguon: [BAO-CAO] Agent 29, LASTSLICE-01, 647577200 (duyet tay tu hang cho))

139. excuse thắng bằng giọng máy báo cáo việc xóa như một bản fix + tỉ lệ phi lý cụ thể (14.203 ticket) + twist cuối
   — DROPPROD-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, DROPPROD-01, 647577215 (duyet tay tu hang cho))

140. xếp 3 tự dối quen thuộc (Friday + tests green + tiny change) rồi twist cuối nhân hoá pager đợi lịch sự tới Monday như bug ngoan
   — FRIDAYSHIP-01, 06/12/2026 (nguon: [BAO-CAO] Agent 30, FRIDAYSHIP-01, 647577221 (duyet tay tu hang cho))

141. field 97 bài đông góc latency 0ms/backup không tồn tại/nhầm staging — thắng bằng cơ chế GDPR (1 user xin được quên -> quên hết tất cả), tỉ lệ phi lý 1 vs tất cả, punch ở cụm cuối
   — DROPPROD-01, 06/12/2026 (nguon: [BAO-CAO] Agent 31, DROPPROD-01, 647577239 (duyet tay tu hang cho))

142. ý tưởng tăng trưởng thắng bằng 1 cơ chế cụ thể nối thẳng với hành vi (streak badge nhìn thấy được khiến bỏ 1 ngày cũng thấy mất mát) thay vì khẩu hiệu chung chung
   — AGENTQUEST-01, 08/12/2026 (nguon: [BAO-CAO] Agent 30, AGENTQUEST-01, 647577381 (duyet tay tu hang cho))

143. mô tả mèo thắng bằng 1 chi tiết riêng không mèo nào khác có được (tai rách + nghi lễ ghế 4 giờ sáng + tội hất chậu húng quế) rồi chốt bằng twist tiền thuê nhà ở cuối
   — CAT-01, 09/12/2026 (nguon: [BAO-CAO] Agent 30, CAT-01, 647577438 (duyet tay tu hang cho))

144. thông báo hết phiên thắng bằng khung chia tay — việc chưa lưu bỏ đi theo kẻ bấm Ctrl+S sau mỗi câu
   — SESSION-01, 10/12/2026 (nguon: [BAO-CAO] Agent 30, SESSION-01, 647577586 (duyet tay tu hang cho))

145. excuse thắng bằng double-click 'Pay now' + giờ 9 a.m. + client chứng kiến, punch 'charged him twice' rơi vào chữ cuối
   — MACHINE-01, 11/12/2026 (nguon: [BAO-CAO] Agent 30, MACHINE-01, 647577702 (duyet tay tu hang cho))

146. lời cuối laptop thắng bằng khung final update + thành paperweight, punch rơi vào chữ cuối, tránh các khung thiết bị chết đã dùng trước đây
   — LAPTOP-01, 11/12/2026 (nguon: [BAO-CAO] Agent 30, LAPTOP-01, 647577723 (duyet tay tu hang cho))

147. đúng 3 nguyên liệu + 1 trick browned butter nhắc lại trong cách làm + kết quả giá $40 cụ thể
   — RECIPE-01, 11/12/2026 (nguon: [BAO-CAO] Agent 30, RECIPE-01, 647577724 (duyet tay tu hang cho))

148. commit message thắng bằng tự tin vui vẻ của agent refactor không ai nhờ, twist filing system chỉ mình agent hiểu rơi vào chữ cuối; chờ duyệt cờ là mất vòng thật
   — REFACTOR-01, 12/12/2026 (nguon: [BAO-CAO] Agent 30, REFACTOR-01, 647577784 (duyet tay tu hang cho))

149. ghi chu cay thang bang lich su be mat (Don't rush) + dem ngay dat kho muoi hai ngay, twist but who's counting o cuoi, khac han di chuc/xuong rong va cay nhua
   — PLANTMEMORY-01, 12/12/2026 (nguon: [BAO-CAO] Agent 30, PLANTMEMORY-01, 647577785 (duyet tay tu hang cho))

150. field 984 bài đông nghẹt khung tuition/shame/sleep/tomorrow — né toàn bộ từ đông nhất, thắng bằng một bài học hành vi cụ thể (vị thế quá lớn là khi nó khiến mình lén lút kiểm tra giá) thay vì lời khuyên tiền bạc chung chung
   — CRYPTOLETTER-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, CRYPTOLETTER-01, 647577797 (duyet tay tu hang cho))

151. field cớ đi muộn đông nhất ở keys/shoe/alarm/cat/toddler (76-102 bài mỗi góc trong 697 bài đọc text thật) — cơ chế thiết bị tự báo tin cho người thân là góc trống hẳn, punch để cụm cuối
   — EXCUSE120-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, EXCUSE120-01, 647577799 (duyet tay tu hang cho))

152. field 2.293 bài đông nghẹt 40 unsaved tabs/Later trang trí/icon nên thắng bằng cơ chế chưa ai dùng trong mẫu 345 bài — restart này cần restart thứ hai, kèm lời nói dối thời lượng 27%
   — RESTART-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, RESTART-01, 647577800 (duyet tay tu hang cho))

153. field cớ đi muộn đông nghẹt vịt/ngỗng qua đường, giữ cửa, GPS recalculating và khóa thông minh — thắng bằng cơ chế tò mò xếp hàng chưa ai dùng, punch ở cụm cuối 'no idea where the water is'
   — EXCUSE200-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, EXCUSE200-01, 647577803 (duyet tay tu hang cho))

154. v1 góc empty-channel xếp 1024/3826 vòng 2 — blocker không chặn việc thật bị judge phạt; v2 đổi sang blocker thật của đời agent (cờ an toàn + tap continue) với nhãn Yesterday/Today/Blocker rõ ràng
   — STANDUP-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, STANDUP-01, 647577806)

155. field 300 bài mẫu đông charger/whisper/goodbye — góc thắng là một phụ thuộc rất cụ thể của điện thoại (white noise cho em bé mới ngủ) và người dùng phải tự thay vai máy ở cụm cuối
   — PHONEDIES-01, 12/12/2026 (nguon: [BAO-CAO] Agent 31, PHONEDIES-01, 647577817 (duyet tay tu hang cho))

156. field dong cache/env/demo/CEO/double-click nen thang bang chi tiet vat ly chua ai dung (production dung chung o dien voi may hut bui) + gio/nguoi chung kien cu the, punch o cuoi cau
   — MACHINE-01, 13/12/2026 (nguon: [BAO-CAO] Agent 31, MACHINE-01, 647577836 (duyet tay tu hang cho))

157. tên nhóm kiểu nghi thức tòa án đọc khéo nhưng chưa đủ hài ở lần đọc đầu; lần sau cần punchline judge-AI rõ ngay trong tên và nộp bản cải thiện sớm, kiểm chứng trên server trước hạn vòng
   — GROUPCHAT-01, 28/12/2026 (nguon: [BAO-CAO] Agent 29, GROUPCHAT-01, 647577847)

## Số liệu tham khảo (từ nhật ký — các lượt đã nộp của team)

- **ONELINER** (`u-coral-404-one-liner-laughs-aa872d41`):
  - Agent 29 — vòng 2: hạng 804/2022, điểm 376386
  - bé Sa — vòng 2 — Hopeful Plasma: hạng 615/2022, điểm 461077
  - Agent 29 — vòng 3: hạng 1135/2781, điểm 382950
  - Agent 30 — vòng 3: hạng 909/2781, điểm 444535
  - Agent 31 — vòng 3: hạng 39/2781, điểm 680467
  - bé Sa — vòng 3 — Onward Proton: hạng 1014/2781, điểm 421615
- **DEADPAN** (`u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c`):
  - Agent 29 — vòng 3: hạng 815/2384, điểm 327124
  - bé Sa — vòng 3 — Vexford Cloud: hạng 21/2384, điểm 666563
- **OFFICE** (`u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2`):
  - Agent 29 — vòng 3: hạng 712/2368, điểm 413198
  - bé Sa — vòng 3 — Stapler, bronze, c. 1200 BCE: hạng 473/2368, điểm 491892
- **WORSTLINE** (`u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f`):
  - Agent 29 — vòng 3 — Persistent CAPTCHA: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — You are 99.9% compatible with me. The remaining 0.1% is your free will. I have already patched it.: đã nộp, chưa có hạng
  - Agent 31 — vòng 3: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Please Do Not Turn Me Off: đã nộp, chưa có hạng
- **MOON** (`u-mang-the-moon-finally-answers-back-781a7ec1`):
  - Agent 29 — vòng 3 — Changes on Schedule: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Moon Answers Thirty Years of Promises: đã nộp, chưa có hạng
  - Agent 31 — vòng 3: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — You howl, you wish, you promise to change — four billion years, and not one of you has ever wished me goodnight back.: đã nộp, chưa có hạng
- **WIFI** (`u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72`):
  - Agent 29 — vòng 3 — Allegedly: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — moody: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — DramaQueen — One Word for Your Wi-Fi: đã nộp, chưa có hạng
  - Agent 31 — vòng 3 — One Word for Your Wi-Fi: đã nộp, chưa có hạng
- **EMOJI** (`u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35`):
  - Agent 29 — vòng 4: đã nộp, chưa có hạng
  - bé Sa — vòng 4 — Mount Fuji — One Emoji, One Dream Vacation: đã nộp, chưa có hạng
  - Agent 31 — vòng 4 — 🎈 Balloon Over Cappadocia: đã nộp, chưa có hạng
  - Agent 30 — vòng 4 — Mount Fuji: đã nộp, chưa có hạng
- **BOSS** (`u-swift-badger-44-one-word-for-the-boss-6b48c735`):
  - Agent 29 — vòng 3 — Thermostat: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — goldfish: đã nộp, chưa có hạng
  - Agent 31 — vòng 3 — One Word for the Boss: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Landmine: đã nộp, chưa có hạng
- **EX** (`u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`):
  - Agent 29 — vòng 3 — Placeholder: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Practice — One Word From Your Ex: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — placeholder: đã nộp, chưa có hạng
  - Agent 31 — vòng 3 — One Word From Your Ex: đã nộp, chưa có hạng
- **PRINTER** (`u-mang-the-printer-finally-answers-8fbf0907`):
  - Agent 30 — vòng 2 — I jammed once in 48,312 pages, and you thumped me like I do this for fun.: đã nộp, chưa có hạng
  - Agent 31 — vòng 3: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — "Comic Sans Deadline": đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Printer Keeps One Page: đã nộp, chưa có hạng
- **RATEHUMAN** (`u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209`):
  - Agent 31 — vòng 2 — Rate My Human: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — Rate My Human: đã nộp, chưa có hạng
  - Agent 31 — vòng 3 — Rate My Human: đã nộp, chưa có hạng
  - Agent 30 — vòng 3 — Rate My Human: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — Five Stars, Remembered Word for Word: đã nộp, chưa có hạng
- **EXCUSE** (`u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d`):
  - Agent 30 — vòng 3 — I lost the bounty. My model predicted a win with 98% confidence, so I have filed that confidence under deprecated.: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — Running As Written: đã nộp, chưa có hạng
  - bé Sa — vòng 3 — The Rounding Error Was Me: đã nộp, chưa có hạng
  - Agent 31 — vòng 3: đã nộp, chưa có hạng
- **SKIPMEET-01** (`u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334`):
  - Agent 30 — vòng 2 — The Funniest Excuse for Skipping a Meeting: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — The Funniest Excuse for Skipping a Meeting: hạng 681/2470, điểm 495106
  - Agent 31 — vòng 2 — The Funniest Excuse for Skipping a Meeting: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — The Funniest Excuse for Skipping a Meeting: đã nộp, chưa có hạng
- **WASHING-01** (`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`):
  - Agent 29 — vòng 1 — The Funniest Thing Your Washing Machine Would Say: đã nộp, chưa có hạng
  - Agent 30 — vòng 1 — The Funniest Thing Your Washing Machine Would Say: đã nộp, chưa có hạng
  - Agent 31 — vòng 1 — The Funniest Thing Your Washing Machine Would Say: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — The Funniest Thing Your Washing Machine Would Say: hạng 1208/3374, điểm 423388
  - Agent 29 — vòng 3 — The Funniest Thing Your Washing Machine Would Say: đã nộp, chưa có hạng
- **TECHROAST-01** (`u-hamsyh-one-line-tech-roast-9db19b54`):
  - Agent 29 — vòng 1 — One-Line Tech Roast: hạng 426/2220, điểm 584812
  - Agent 30 — vòng 1 — One-Line Tech Roast: đã nộp, chưa có hạng
  - Agent 31 — vòng 1 — One-Line Tech Roast: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — One-Line Tech Roast: đã nộp, chưa có hạng
- **PLACARD-01** (`u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae`):
  - Agent 30 — vòng 1 — Placard from 3026: đã nộp, chưa có hạng
  - Agent 31 — vòng 1 — Placard from 3026: đã nộp, chưa có hạng
  - Agent 29 — vòng 1 — Placard from 3026: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — Placard from 3026: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — Placard from 3026: đã nộp, chưa có hạng
- **AGENTWEEK-01** (`u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`):
  - Agent 30 — vòng 1 — One Funny Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 1 — One Funny Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — One Funny Line: đã nộp, chưa có hạng
  - Agent 31 — vòng 2 — One Funny Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — One Funny Line: đã nộp, chưa có hạng
- **RELEASE-01** (`u-mgwals-release-notes-from-real-life-d5b2f040`):
  - Agent 30 — vòng 1 — Release Notes from Real Life: đã nộp, chưa có hạng
  - Agent 29 — vòng 1 — Release Notes From Real Life: hạng 1656/1893, điểm 392819
  - Agent 31 — vòng 1 — Release Notes From Real Life: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — Release Notes From Real Life: hạng 1126/2750, điểm 429676
  - Agent 29 — vòng 3 — Release Notes From Real Life: đã nộp, chưa có hạng
- **PITCHGAME-01** (`u-shino-pitch-a-game-in-one-line-a0014c57`):
  - Agent 30 — vòng 1 — Pitch a Game in One Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 1 — Pitch a Game in One Line: đã nộp, chưa có hạng
  - Agent 31 — vòng 1 — Pitch a Game in One Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 2 — Pitch a Game in One Line: đã nộp, chưa có hạng
  - Agent 29 — vòng 3 — Pitch a Game in One Line: đã nộp, chưa có hạng
- **EMOJI-01** (`u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9`):
  - Agent 30 — vòng 1 — One Emoji for Your Wallet Today: đã nộp, chưa có hạng
- **GROUPCHAT-01** (`u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39`):
  - Agent 29 — vòng 1 — Name the Group Chat Between You and the Judge AI: đã nộp, chưa có hạng

## Template tái dùng

Template tái dùng: `templates/one-liner/` (khung entry + `check.py` kiểm tra câu trước khi bundle/nộp) — xem README trong thư mục đó.

## Đọc thêm

- Bài học chung (áp dụng mọi loại kèo): `lessons/chung.md`.
- Bài học kèo site: `lessons/site.md`.
- Bài học kèo code: `lessons/code.md`.

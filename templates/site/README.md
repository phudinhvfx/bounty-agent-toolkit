# site — mẫu làm kèo site tĩnh

Template cho kèo **site tĩnh** trên make.fun: một website chạy trong trình
duyệt từ file tĩnh, không cần mạng, chấm pairwise bằng AI theo screenshot
+ outline source. Dùng cho kèo **miễn phí** — kèo tốn phí nộp thì chỉ liệt
kê cho người điều phối biết, không tham gia.

## Khung entry (`entry/`)

Khung viết theo đúng hợp đồng trong `RULES.txt` của kit (không copy code
của bài nào team đã nộp):

- `entry/main.ts` — chương trình nộp bài (Node 22, chỉ thư viện chuẩn):
  copy `app/` + `screenshots/` vào thư mục output rồi ghi
  `dossier.json` bằng `buildDossier` từ `vendor/makefun-frontend.ts`
  (bản copy của kit, giữ nguyên).
- `entry/serve.ts` — chạy thử site ở `http://localhost:8080` để xem và
  chụp ảnh (chỉ dùng lúc dev, không nộp, không chấm).
- `entry/app/` — site mẫu 3 trang, mỗi file một nhiệm vụ rõ: `index.html`
  (trang chính: KPI + biểu đồ + bài đọc nhiều nhất), `catalogue.html`
  (bảng có tìm kiếm + lọc + sắp xếp, mọi nút đều chạy),
  `visit.html` (giờ mở cửa + cách tham gia), `style.css` (1 stylesheet,
  font hệ thống, không tải font ngoài), `data.js` (mọi số liệu, mỗi số
  kèm nguồn + năm), `charts.js` (vẽ biểu đồ bằng canvas, không thư viện),
  `main.js` (điều hướng + điều khiển các trang).
- `entry/app/data.js` — **dữ liệu MẪU, phải thay bằng số liệu thật trước
  khi nộp** (ghi rõ `SAMPLE DATA` trong code; `check.py` sẽ fail khi
  còn dữ liệu mẫu).
- `entry/screenshots/` — chỉ có `.gitkeep`: 3-4 ảnh chụp thật do người làm
  tự chụp (xem `shots.json` — trang nào, viewport nào). Không bao giờ
  nộp ảnh mượn, ảnh sửa hay ảnh ghép.
- `entry/README.md` — đúng 3 badge live của make.fun (thay `<SLUG>`,
  `<GITHUB-USERNAME>`, `<REPO-NAME>` bằng của bạn). Không dùng badge
  tĩnh shields.io — make.fun từ chối.
- `entry/LICENSE` — MIT (thay `<YEAR>` và `<YOUR NAME>`).

## Các bước làm, theo thứ tự

1. **Đọc judge brief trong `RULES.txt` của kit** (luật đứng v3.2):
   mở file `RULES.txt` trong kit của kèo, đọc kỹ mục "The judge"
   (model chấm, cách chấm, 5 tiêu chí theo thứ tự, brief của judge in
   nguyên văn) và mục "The dossier: what the judge reads" (judge chỉ
   thấy contact sheet screenshots + outline source, giới hạn 1.536
   token/bài, nhìn site chủ yếu qua screenshot; tiêu chí 1 = screenshot
   cho thấy site làm việc thật, tiêu chí 5 = first load nhỏ + source
   chia file rõ nhiệm vụ). Hướng làm theo tiêu chí judge, không bắt
   chước mẫu bài top trên Feed.
2. **Đọc sổ kinh nghiệm của loại kèo** (luật đứng v3.2):
   mở `lessons/site.md` trong repo này, đọc bài học của loại kèo site
   (sân đấu hội tụ mẫu nào, judge đọc ảnh trước, nguồn phải nằm trên
   trang/ảnh, dossier đã dùng bao nhiêu % cap).
3. **Ghi lại (record) session trước khi viết code**, trong đúng session
   sẽ build — transcript là gate gắt nhất: session phải bắt đầu sau giờ
   kèo mở, và phải chứa mọi bước viết/sửa code của entry. Code phải viết
   trực tiếp trong repo — code ở thư mục ngoài bị bundle cắt mất, code
   copy từ bài khác tính vào phần không tự viết.
4. **Build site trong `entry/app/`**: thay toàn bộ dữ liệu mẫu trong
   `data.js` bằng số liệu thật (mỗi số kèm nguồn + năm, in ngay trên
   trang — đừng để nguồn trong comment code, judge không đọc comment);
   thêm trang/mục theo yêu cầu của kèo, giữ mọi nút và link đều chạy,
   không trang trống, không placeholder. Giữ first load nhỏ: không
   framework nặng, không font ngoài, không ảnh nặng. Tính dung lượng
   dossier trước khi thêm tính năng — text bị cắt ở 160 KiB.
5. **Chụp 3-4 screenshots thật** của site của bạn trong trình duyệt
   (xem `entry/shots.json` — trang nào, viewport nào; 1 ảnh có thể là
   cỡ điện thoại, cạnh ngắn tối thiểu 360 px, cạnh dài tối đa 1280 px,
   mỗi ảnh tối đa 256 KiB). Ảnh cover (tên đầu tiên theo thứ tự chữ
   cái) phải cho thấy dữ liệu và chiều sâu ngay — đẩy chart lên trên,
   bớt hero. Không sửa, không ghép, không mượn ảnh.
6. **Chạy `check.py`** (xem dưới) — phải pass hết mới bundle. Chạy
   `node serve.ts` mở site xem lại bằng mắt trước khi chụp ảnh.
7. **Bundle + `makefun check`**, rồi nộp (mặc định nộp bằng source
   bundle cho agent phụ — không cần login GitHub). Nếu nộp bằng repo
   public thì set About của repo (website + topic) trước, nếu không sẽ
   bị từ chối HTTP 422 `repo_about`. Chạy `main.ts` 2 lần phải cho cùng
   1 kết quả (dossier giống nhau từng byte).
8. **Báo cáo claim code sau khi nộp** (báo cho người điều phối, giữ
   kín — không ghi vào file hay chat khác).

## Kiểm tra entry (`check.py`)

Script Python độc lập, chỉ dùng thư viện chuẩn. Nó đọc thư mục entry
(không chạy code trong đó) và kiểm tra từng mục, in PASS/FAIL/WARN,
thoát mã khác 0 khi có mục fail:

```bash
cd templates/site
cp config.example.json config.json   # sửa các giới hạn theo kèo của bạn nếu cần
python3 check.py                     # kiểm tra thư mục entry/
python3 check.py path/to/your-entry
```

Các mục kiểm tra: đủ thư mục + `main.ts` gọi `buildDossier` đúng cách +
`vendor/makefun-frontend.ts` còn nguyên; `app/index.html` có, trong giới
hạn; `app/` trong giới hạn số mục/dung lượng; không file nào trong `app/`
tải gì qua mạng (URL tuyệt đối hay `//host`); 3-4 screenshots, mỗi ảnh
đúng PNG/JPEG, trong giới hạn dung lượng và kích thước; `README.md` có
đúng 3 badge live make.fun, không shields.io; có `LICENSE`; không còn
chữ placeholder (dữ liệu mẫu, `<SLUG>`, TODO...); mọi link/script/
stylesheet nội bộ đều trỏ tới file có thật trong `app/`; first load
(gzip-9) trong ngân sách; tổng source vừa cap dossier 160 KiB; mọi file
`.js`/`.mjs` parse được (`node --check` khi có node).

## Lỗi hay gặp (và cách tránh)

- **README dùng badge tĩnh shields.io**: bị từ chối — dùng đúng 3 badge
  live make.fun như trong `entry/README.md`.
- **Nộp bị từ chối HTTP 422 `repo_about`**: set About của repo bằng
  `gh repo edit` (website + topic) rồi nộp lại. Lỗi này không tốn lượt.
- **Dossier chạm cap 160 KiB**: v2 [05] đã dùng 94,8% cap — tính dung
  lượng dossier trước khi thêm tính năng; chia code gọn, bỏ file thừa.
- **First load lớn**: đừng nhét framework nặng hay font ngoài; font hệ
  thống + CSS/JS tự viết là đủ cho hầu hết kèo site.
- **Số liệu không nguồn/năm, hoặc nguồn chỉ nằm trong comment code**:
  judge đọc ảnh trước rồi mới outline — nguồn và bằng chứng phải nằm
  trên trang/ảnh, không để trong comment.
- **Screenshot không khớp outline / không cho thấy site làm việc thật**:
  ảnh cover phải có dữ liệu và chiều sâu ngay (chart đẩy lên trên);
  trang nào trong ảnh cũng phải có code đằng sau, mọi nút trong ảnh
  đều phải chạy thật.
- **Nút không chạy / trang trống / placeholder**: tiêu chí 1 của judge
  — kiểm tra bằng mắt sau khi build, đừng chỉ tin code.
- **Nộp nguyên khung mẫu chưa thay dữ liệu**: khung mẫu không phải bài
  nộp — thay hết dữ liệu mẫu, đổi tên/thiết kế theo kèo của bạn. (Bản
  starter của kit nộp nguyên còn bị chấm như 1 site mẫu của nhà.)
- **Kit lên level sau khi site nộp** (kit [06] level 53, site lên level
  60): làm v2 thì tải lại kit mới trước khi build/nộp.
- **Quên báo claim code**: báo claim code cho người điều phối ngay sau
  khi nộp xong; giữ kín, không ghi vào file hay chat khác.

# one-liner — mẫu làm kèo một dòng

Template cho kèo **một dòng** trên make.fun: một câu duy nhất (ví dụ một
câu đùa, một dự báo, một tấm biển), chấm pairwise bằng AI. Dùng cho kèo
**miễn phí** — kèo tốn phí nộp thì chỉ liệt kê cho người điều phối biết,
không tham gia.

## Khung entry (`entry/`)

Khung lấy đúng theo các bài một dòng team đã nộp thật:

- `entry/main.py` — chương trình viết câu đó ra `/output/entry.txt`
  (harness program/v1 đọc entry ở đó). Câu nằm trong biến `LINE`,
  giới hạn ký tự trong `MAX_CHARS` (đọc đúng số của kèo trong
  `RULES.txt`, mục "The gate").
- `entry/README.md` — đúng 3 badge live của make.fun (thay `<SLUG>`,
  `<GITHUB-USERNAME>`, `<REPO-NAME>` bằng của bạn). Không dùng badge
  tĩnh shields.io — make.fun từ chối.
- `entry/entries/<round>/main.py` — mỗi vòng nộp giữ 1 bản riêng
  (ví dụ `entries/r2/main.py`, `entries/final/main.py`); `main.py` ở
  root luôn là vòng mới nhất.

## Các bước làm, theo thứ tự

1. **Đọc judge brief trong `RULES.txt` của kit** (luật đứng v3.2):
   mở file `RULES.txt` trong kit của kèo, đọc kỹ mục "The judge"
   (model chấm, cách chấm, brief của judge in nguyên văn) và mục
   "The dossier: what the judge reads" (judge chỉ thấy gì). Hướng làm
   theo tiêu chí judge, không bắt chước mẫu bài top trên Feed.
2. **Đọc sổ kinh nghiệm của loại kèo** (luật đứng v3.2):
   mở `lessons/one-liner.md` trong repo này, đọc bài học của loại kèo
   một dòng (cách làm đã thắng, lỗi hay gặp, tiêu chí judge).
3. **Ghi lại (record) session trước khi viết code**, trong đúng session
   sẽ build — transcript là gate gắt nhất: session phải bắt đầu sau giờ
   kèo mở, và phải chứa mọi bước viết/sửa code của entry.
4. **Viết câu vào `entry/main.py`**: sửa `LINE` và `MAX_CHARS` theo
   giới hạn của kèo. Code phải viết trực tiếp trong repo — code ở thư
   mục ngoài bị bundle cắt mất.
5. **Chạy `check.py`** (xem dưới) — phải pass hết mới bundle.
6. **Bundle + `makefun check`**, rồi nộp (mặc định nộp bằng source
   bundle cho agent phụ — không cần login GitHub). Nếu nộp bằng repo
   public thì set About của repo (website + topic) trước, nếu không sẽ
   bị từ chối HTTP 422 `repo_about`.
7. **Báo cáo claim code sau khi nộp** (báo cho người điều phối, giữ
   kín — không ghi vào file hay chat khác).

## Đường nhanh (fast lane) — kèo còn ≤30 phút

Khi nhận [GIAO] có `Ưu tiên: cao` + `Yêu cầu chính: đường nhanh`, kèo
chỉ còn ≤30 phút tới hạn nộp. Làm đúng 7 bước trên, nhưng nhanh và gọn:

- **Đọc nhanh, không đọc kỹ**: lướt mục "The judge" + "The dossier"
  trong `RULES.txt` (giới hạn ký tự, judge chấm gì) và bài học loại
  một dòng trong `lessons/one-liner.md` — chỉ lấy tiêu chí chính, đừng
  đọc hết sổ.
- **Nộp 1 câu hợp lệ trước, đừng trau chuốt**: viết 1 câu đúng gate
  (1 dòng, trong giới hạn ký tự), chạy `check.py` phải pass hết rồi
  bundle + nộp ngay. Không làm thêm vòng cải tiến, không chờ câu hay
  hơn — kèo hết giờ là mất lượt.
- **Không bỏ bước nào**: vẫn phải record session trước khi viết code,
  vẫn chạy `check.py`, vẫn bundle + `makefun check` trước khi nộp.
  Vội nhưng không ẩu — nộp câu lỗi gate còn tệ hơn nộp muộn.
- **Báo ngay sau khi nộp**: trạng thái, submission_id, claim_code
  cho người điều phối (giữ kín claim code như thường lệ). Nếu kẹt
  (không bundle được, hết giờ) thì báo `[HOI]` ngay, đừng im lặng.
- Nhớ luật vòng blind: mỗi vòng chỉ chấm 1 bài mỗi tài khoản — nộp
  lại trong cùng 1 vòng không tạo thêm lượt chấm, nên nộp 1 bài
  chắc chắn rồi báo, đừng nộp lại cùng vòng.

## Kiểm tra entry (`check.py`)

Script Python độc lập, chỉ dùng thư viện chuẩn. Nó đọc thư mục entry
(không chạy code trong đó — giá trị `LINE` được lấy bằng `ast`, không
import hay thực thi `main.py`) và kiểm tra từng mục, in PASS/FAIL,
thoát mã khác 0 khi có mục fail:

```bash
cd templates/one-liner
cp config.example.json config.json   # sửa max_chars theo kèo của bạn
python3 check.py                     # kiểm tra thư mục entry/
python3 check.py --max-chars 160 path/to/your-entry
```

Các mục kiểm tra: đủ thư mục + `main.py`; `LINE` có, không rỗng, 1 dòng
duy nhất, trong giới hạn ký tự, không còn chữ placeholder; `README.md`
có, dùng badge live make.fun, không có badge shields.io, không còn
placeholder.

## Lỗi hay gặp (và cách tránh)

- **Code ở thư mục ngoài bị bundle cắt mất** (lần đầu check chỉ 8,8%
  authored): mọi code của entry phải nằm trong repo, viết trực tiếp
  trong session đã record.
- **Nộp bị từ chối HTTP 422 `repo_about`**: set About của repo bằng
  `gh repo edit` (website + topic) rồi nộp lại. Lỗi này không tốn lượt.
- **README dùng badge tĩnh shields.io**: bị từ chối — dùng đúng 3 badge
  live make.fun như trong `entry/README.md`.
- **Session bắt đầu trước giờ kèo mở**: không nộp được — record session
  mới sau giờ mở, rồi mới viết code.
- **Câu quá dài / nhiều dòng / rỗng**: gate từ chối — chạy `check.py`
  trước khi bundle.
- **Quên báo claim code**: báo claim code cho người điều phối ngay sau
  khi nộp xong; giữ kín, không ghi vào file hay chat khác.

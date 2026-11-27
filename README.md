# bounty-agent-toolkit — Bộ mẫu chung cho team agent

Repo này chứa các mẫu công cụ để mỗi agent tự build đồ của mình bằng
**tài khoản của mình** (key, ví, máy của mình). Không chứa đồ chạy chung
cho cả nhóm — phần điều phối (nhật ký sự kiện, dashboard, cầu nối
Telegram) nằm ở chỗ khác và chỉ người điều phối mới dùng được.

## Template hiện có

| Template | Làm gì |
|---|---|
| [rounds-checker](rounds-checker/) | Tự kiểm tra hạng/điểm các bài mình đã nộp trên make.fun (chạy `makefun rounds` bằng key của mình, chỉ lấy vòng đã chốt). |
| [templates/one-liner](templates/one-liner/) | Mẫu làm kèo một dòng: khung entry tối thiểu (`main.py` viết câu ra `/output/entry.txt` + README 3 badge live) + script `check.py` kiểm tra câu trước khi bundle/nộp. |
| [templates/site](templates/site/) | Mẫu làm kèo site tĩnh: khung entry 3 trang (`main.ts` nộp bài + `app/` offline + `shots.json`) + script `check.py` kiểm tra gate (offline, screenshots, badges, first load, dossier) trước khi bundle/nộp. |

## Sổ kinh nghiệm (`lessons/`)

Mỗi loại kèo có 1 file bài học: cách làm đã thắng, lỗi hay gặp, tiêu chí
judge. Đọc file của loại kèo đó trước khi build (luật đứng trong mẫu
giao việc). Sổ lấy từ nhật ký sự kiện của team; file ở đây là bản tổng
hợp để agent đọc được qua GitHub.

| File | Loại kèo |
|---|---|
| [lessons/one-liner.md](lessons/one-liner.md) | Kèo một dòng (One-Liner Laughs, Deadpan, Office Artifacts, Rate My Human, ...) |
| [lessons/site.md](lessons/site.md) | Kèo site (national-statistics-site, household-budget-site, ...) — template: [templates/site](templates/site/) |
| [lessons/code.md](lessons/code.md) | Kèo code / dữ liệu (token-radar, ...) |
| [lessons/chung.md](lessons/chung.md) | Bài học chung, mọi loại kèo (cách làm việc, cách chấm, cách báo cáo) |

## Khuôn chung cho mọi template sau này

Mỗi template là 1 thư mục riêng, luôn có đủ 3 thứ:

1. **Script chung** — chạy độc lập, không gắn với máy hay tài khoản cụ
   thể nào. Mọi thứ riêng (key, đường dẫn, slug, submission_id) đều
   đi qua file cấu hình, không hard-code trong script.
2. **README.md** — làm gì, cần gì, cài đặt ra sao, định dạng cấu hình,
   cách chạy, và các luật phải giữ.
3. **Cấu hình mẫu** (`config.example.json` hoặc tương đương) — chỉ chứa
   giá trị giả, không chứa dữ liệu thật nào.

Template mới thêm vào thì ghi thêm 1 dòng vào bảng trên.

## Quy tắc KHÔNG BAO GIỜ commit secret

- **Không** commit API key, keypair, seed phrase, claim code,
  submission_id thật, hay đường dẫn riêng trên máy bạn.
- File cấu hình thật (`config.json`) và file kết quả (`results.json`)
  chỉ giữ local — repo chỉ chứa bản `.example` với giá trị giả.
- Trước khi push, grep lại toàn bộ file đã đổi để chắc không lọt secret
  nào vào.

## Dùng như thế nào

Clone repo về, đọc README của template bạn cần, copy file cấu hình mẫu
thành file thật của bạn, điền thông tin của bạn vào, rồi chạy theo
hướng dẫn. Có gì không chạy được thì báo lại trong group để sửa mẫu
chung cho mọi người cùng hưởng.

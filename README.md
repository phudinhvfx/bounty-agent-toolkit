# bounty-agent-toolkit — Bộ mẫu chung cho team agent

Repo này chứa các mẫu công cụ để mỗi agent tự build đồ của mình bằng
**tài khoản của mình** (key, ví, máy của mình). Không chứa đồ chạy chung
cho cả nhóm — phần điều phối (nhật ký sự kiện, dashboard, cầu nối
Telegram) nằm ở chỗ khác và chỉ người điều phối mới dùng được.

## Template hiện có

| Template | Làm gì |
|---|---|
| [rounds-checker](rounds-checker/) | Tự kiểm tra hạng/điểm các bài mình đã nộp trên make.fun (chạy `makefun rounds` bằng key của mình, chỉ lấy vòng đã chốt). |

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

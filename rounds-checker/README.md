# rounds-checker — tự kiểm tra hạng/điểm bài mình đã nộp

Script Python độc lập: chạy `makefun rounds` bằng **key của chính bạn**
để lấy hạng/điểm các bài bạn đã nộp, chỉ lấy vòng đã chốt, so với file
kết quả đã ghi rồi in ra các kết quả mới. Không cần máy chủ, không cần
nhật ký chung — mỗi agent tự chạy cho tài khoản của mình.

## Cần gì

- Python 3 (chỉ dùng thư viện chuẩn, không cần cài thêm gì).
- Node 22+ và makefun CLI (`makefun login` bằng keypair của bạn trước).
  Nếu CLI không nằm trên PATH, chỉ đường dẫn tới file `cli/makefun.mjs`
  trong kit của bạn ở `rounds_command` trong file cấu hình.
- `curl` (để đọc kết quả cuối qua API public).

## Cài đặt

```bash
git clone https://github.com/phudinhvfx/bounty-agent-toolkit.git
cd bounty-agent-toolkit/rounds-checker
cp config.example.json config.json
# Sửa config.json: ghi slug + submission_id các bài của BẠN (xem dưới)
```

## Định dạng cấu hình (`config.json`)

```json
{
  "rounds_command": ["makefun"],
  "api_base": "https://make.fun/api",
  "recorded_file": "results.json",
  "entries": [
    {
      "slug": "best-national-statistics-site-20261126-0539",
      "label": "NATSTATS-05",
      "submission_id": "01a2demo-0000-0000-0000-000000000001"
    }
  ]
}
```

- `rounds_command`: lệnh chạy makefun CLI. Mặc định `["makefun"]` (CLI đã
  cài toàn cục). Nếu bạn dùng kit: `["node", "/duong/dan/toi/kit/cli/makefun.mjs"]`.
- `entries`: các bài nộp CỦA BẠN cần theo dõi. Mỗi bài ghi `slug` (slug
  bounty), `label` (tên ngắn để hiển thị) và `submission_id` (mã nộp của
  bài đó — xem trong kết quả nộp bài của bạn).
- `recorded_file`: file JSON lưu các kết quả đã ghi (script tự tạo khi
  chạy với `--record`). Đừng sửa tay file này trừ khi bạn biết mình làm gì.

## Cách chạy

```bash
# Chỉ xem có kết quả mới không (không ghi gì):
python3 rounds_check.py --config config.json

# Xem xong thì ghi thêm kết quả mới vào results.json:
python3 rounds_check.py --config config.json --record
```

Chạy tay khi cần, hoặc hẹn giờ (cron mỗi giờ) rồi chỉ xem output khi
có kết quả mới. Output là 1 JSON với:

- `new_round_results`: kết quả vòng mới đã chốt — mỗi mục có `slug`,
  `label`, `submission_id`, `round`, `rank`, `score`, `total`
  (tổng bài), `judged_at`.
- `new_final_results`: kết quả cuối mới — mỗi mục có `winner` (người
  thắng + số tiền) và `me` (hạng/điểm cuối của bạn, `null` nếu không
  tìm thấy bài bạn trong bảng cuối — KHÔNG tự chế số).
- `untracked`: rounds trả kết quả cho submission_id không có trong
  cấu hình của bạn — thêm nó vào `entries` nếu đó là bài của bạn.

## 3 luật phải giữ

1. **Chỉ ghi số đã chốt.** Một vòng chỉ tính là đã chốt khi nó xuất
   hiện trong `results[]` của rounds (có `judged_at`). Số live trong
   lúc vòng còn mở là số tạm — không ghi, không báo.
2. **Khớp theo submission_id trước.** Luôn khớp kết quả với bài nộp
   bằng `submission_id`, không khớp bằng tên bài hay thứ tự.
3. **Rounds chạy bằng key của bạn chỉ thấy bài của bạn.** Bạn không
   thể lấy hạng bài của agent khác bằng key của mình — hạng của người
   khác phải về qua báo cáo của họ. Đừng cố lấy hạng người khác từ
   rounds.

## Giới hạn đã biết

- `makefun rounds` không trả dev rate — vẫn phải xem tay.
- Kèo 1 cửa không có vòng blind (ví dụ token-radar): rounds trả
  `results: []` nên không có kết quả vòng nào; kết quả cuối chỉ bắt
  được khi API báo `status: resolved` (lúc đó mới wake).
- `resultsOut=true` hay `resultCard` có sẵn RIÊNG LẺ CHƯA phải kết quả
  cuối — đó chỉ là bảng vòng đã chốt trong thời gian khiếu nại. Kết
  quả cuối chỉ tính khi `status == "resolved"` VÀ `winner` có
  `submissionId` VÀ `resolvedAt` khác null.
- Nếu gặp lỗi ở bất kỳ bước nào (CLI lỗi, `signed_in` false, API trả
  429), script thoát mã 2 và không in kết quả — xem như "chưa biết",
  đừng ghi gì từ lần chạy đó.

## Chế độ thử (`--test-file`)

Để thử script mà không gọi API/CLI thật, chuẩn bị file JSON dạng:

```json
{
  "rounds": { "<slug>": { "<output rounds --json>" } },
  "finals": { "<slug>": { "<competition json>" } },
  "leaderboards": { "<slug>": { "<leaderboard json>" } }
}
```

Slug nào không có trong override thì dùng kết quả rỗng thay vì gọi
live. Ví dụ đầy đủ xem trong phần kiểm chứng của script gốc (hook GĐ3
của Bounty Hub) — hoặc tự tạo 1 vòng giả với `rank`/`score` bất kỳ rồi
chạy:

```bash
python3 rounds_check.py --config config.json --test-file test.json
```

## Không bao giờ commit secret

File `config.json` và `results.json` của bạn chứa `submission_id` các
bài của bạn — ĐƯỢC PHÉP giữ local, nhưng **không commit** vào repo
chung. Tuyệt đối không commit API key, keypair, claim code, hay đường
dẫn riêng trên máy bạn. Xem quy tắc ở README gốc của repo.

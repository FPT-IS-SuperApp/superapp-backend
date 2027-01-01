# Báo cáo kiểm tra

Mỗi báo cáo một file, tên `YYYY-MM-DD-<loại>.md`, ví dụ `2027-04-10-pentest.md`. Cùng ngày có hai báo cáo cùng loại thì thêm phạm vi ở cuối: `2027-04-10-pentest-api.md`. Bốn loại dưới đây dùng chung cho cả ba repo.

| Loại | Nội dung ở repo này |
|---|---|
| `review` | Soát code hoặc kiến trúc rộng hơn một PR. Soát từng PR thì ghi ngay trên PR |
| `pentest` | Thử tấn công API, đăng nhập và phân quyền, giải nén gói |
| `hieu-nang` | Đo thời gian trả lời và thời gian kiểm gói, so với PERF-1 và PERF-4 |
| `doi-chieu-spec` | So `openspec/specs/` với code đang chạy và AC trong `specs/use-cases/` |

- Đầu báo cáo ghi: commit hoặc tag được kiểm, môi trường, người làm, lệnh đã chạy, phần chưa kiểm được.
- Mỗi lỗi ghi mức (chặn, nặng, nhẹ), vị trí, hậu quả, cách sửa, và link issue hoặc PR sửa.
- Người ngoài nhóm đọc được repo này. Lỗi chưa sửa thì không ghi cách khai thác chi tiết.
- Không chép bí mật hay dữ liệu cá nhân vào báo cáo.
- Báo cáo không phải nơi sửa yêu cầu. Lỗi cần đổi hành vi thì mở spec PR.

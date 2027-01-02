# Gói mini-app

Gói là file .zip có manifest.json ở thư mục gốc. Đây là bản nháp, dùng tới khi có phần B và đặc tả gói (việc YC-06).

```json
{
  "id": "vn.fpt.demo.leave",
  "name": "Nghỉ phép",
  "version": "1.0.0",
  "entry": "index.html",
  "minHostVersion": "0.3.0",
  "permissions": [
    {"name": "user.profile", "reason": "Ghi tên người gửi đơn"},
    {"name": "notification", "reason": "Báo khi đơn được duyệt"}
  ],
  "domains": ["api.example.com"]
}
```

| Trường | Ràng buộc |
|---|---|
| id | Trùng với mã đã đăng ký trên CMS, theo luật đặt mã ở FR-3.2, không đổi giữa các phiên bản (FR-5.8). |
| name | Trùng với tên đăng ký trên CMS (FR-5.8). |
| version | Dạng ba số, chưa từng dùng, lớn hơn mọi bản từng được duyệt, trùng số nhập lúc tải lên (FR-3.19, FR-5.8). |
| entry | File có thật trong gói. |
| minHostVersion | App chủ cũ hơn số này thì không mở mini-app và nhắc cập nhật (FR-1.16). |
| permissions | Chỉ nhận các quyền ở mục 6.2. Mỗi quyền phải có lý do (FR-5.12). |
| domains | Các tên miền mà mini-app được gọi tới (FR-1.23). |

Giới hạn một gói là 20 MB khi nén, 100 MB sau khi giải nén và 2.000 file. Gói chỉ chứa file chữ, ảnh, font, âm thanh và video (FR-5.14).

## Danh sách quyền

| Quyền | Cho phép | Hỏi người dùng |
|---|---|---|
| user.profile | Đọc mã, tên hiển thị và nhóm của người dùng, xin token danh tính. | Có, ở lần dùng đầu tiên (FR-2.8). |
| camera | Chụp ảnh qua màn hình camera của app. | Có, ở lần dùng đầu tiên (FR-2.3). |
| notification | Hiện thông báo trên máy và nhận thông báo từ máy chủ của mini-app. | Có, ở lần dùng đầu tiên (FR-2.3). |

## Luật nằm ở đâu

Luật kiểm gói được dẫn lại ở nhiều nơi. Đổi một luật thì sửa hết các chỗ này trong cùng spec PR:

- Giới hạn 20 MB, 100 MB, 2.000 file: FR-5.2, UC-04 (E2), AC-04.6, AC-05.1, CT-01 ở `entities/catalog.md`, và trang này. Trong `openspec/` con số có thể viết theo byte, ví dụ 20.000.000. QD-35 giữ lý do.
- Luật đặt mã mini-app: FR-3.2, AC-04.12. QD-68 giữ lý do.
- Loại file được nhận: FR-5.14, AC-05.18, và trang này. QD-58 giữ lý do.

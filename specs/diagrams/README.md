# Sơ đồ

Sơ đồ viết bằng Mermaid trong file `.md`: GitHub tự vẽ, diff đọc được, agent đọc được. Không dùng ảnh chụp hay file từ công cụ vẽ, vì không ai sửa lại được.

| File | Trả lời câu hỏi |
|---|---|
| [use-cases.md](use-cases.md) | Ai dùng được việc gì? |
| [architecture.md](architecture.md) | Hệ thống có những phần nào, phần nào gọi phần nào? |
| [sequences.md](sequences.md) | Một việc đi qua các phần theo thứ tự nào, hỏng thì sao? |
| [data-model.md](data-model.md) | Lưu những gì, nối với nhau thế nào? |
| [../entities/catalog.md](../entities/catalog.md) | Một phiên bản đi qua chín trạng thái nào? |

## Chọn loại hình

| Muốn nói | Loại | Đặt ở |
|---|---|---|
| Ai làm gì | Use case | `use-cases.md` |
| Các phần và chiều gọi | Flowchart theo C4 | `architecture.md` |
| Thứ tự gọi giữa từ hai phần trở lên | Sequence | `sequences.md`. Luồng riêng của một change thì ở `design.md` của change đó |
| Trạng thái và điều kiện chuyển | State | File entity, ngay trên bảng CT |
| Dữ liệu | ER | `data-model.md`. Mức bảng và cột thì ở LLD của module |

Khung sẵn cho từng loại: [_template.md](_template.md).

## Luật vẽ

- Một hình trả lời một câu hỏi, không quá khoảng 12 ô. Nhiều hơn thì tách.
- Hình không thêm luật mới. Luật nằm ở UC, FR, CT; dưới hình dẫn mã.
- Tên ô theo [glossary.md](../glossary.md). Mã ô viết tiếng Anh, nhãn viết tiếng Việt.
- Nhãn có dấu ngoặc, dấu hai chấm hoặc dấu chấm phẩy thì đặt trong `"..."`. Trong sequence thì không dùng dấu chấm phẩy.
- Dưới mỗi hình ghi một câu: hình nói gì, lấy từ đâu. Phần tự suy ra thì ghi "đề xuất, chưa duyệt".
- Đổi UC, CT hay kiến trúc thì sửa hình trong cùng PR.

## Kiểm hình

CI vẽ thử mọi hình trong `specs/` và `docs/`, sai cú pháp thì đỏ. CI không biết hình đúng nội dung hay không, nên người duyệt mở tab xem trước trên GitHub. Chạy trên máy:

```powershell
npx -y @mermaid-js/mermaid-cli@12.2.0 -i specs/diagrams/sequences.md -o "$env:TEMP\sequences.md"
```

Mở file `.svg` cạnh file kết quả để xem.

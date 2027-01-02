# Yêu cầu nghiệp vụ và phạm vi

Doanh nghiệp cần một ứng dụng hợp nhất chứa nhiều dịch vụ, mỗi dịch vụ là một mini-app do một đội phát triển riêng. Hiện các gói mini-app được kiểm duyệt thủ công trước khi phát hành. Cách làm này tốn thời gian và dễ bỏ sót lỗi bảo mật hoặc lỗi khai báo quyền.

Sản phẩm gồm ba phần:

- Nền tảng Super App: App chủ trên điện thoại, SDK cho mini-app, và CMS để quản lý, phát hành mini-app.
- AI Agent kiểm duyệt: Pipeline phân tích gói .zip và lập báo cáo rủi ro. Người duyệt đọc báo cáo rồi quyết định.
- App con: Ba mini-app là Hoàn ứng chi phí, Nghỉ phép và Duyệt đơn, dùng chung một máy chủ lưu đơn.

Hình đường đi của một mini-app nằm ở [diagrams/architecture.md](../diagrams/architecture.md).

## Chín yêu cầu

| Mã | Tên |
|---|---|
| [R1](R1-app-chu.md) | App chủ |
| [R2](R2-sdk-js-bridge.md) | SDK và JS bridge |
| [R3](R3-cms.md) | CMS quản lý mini-app |
| [R4](R4-thong-ke-loi.md) | Thống kê và giám sát lỗi |
| [R5](R5-pipeline-quet-tinh.md) | Pipeline và phân tích tĩnh |
| [R6](R6-ai-agent.md) | AI Agent lập báo cáo rủi ro |
| [R7](R7-giao-dien-duyet.md) | Giao diện duyệt |
| [R8](R8-do-do-chinh-xac.md) | Đo độ chính xác |
| [R9](R9-app-con-may-chu-don.md) | App con và máy chủ lưu đơn |

R1 đến R8 lấy từ đề bài 3. R9 do nhóm đề xuất.

## Ngoài phạm vi

Phạm vi gồm toàn bộ R1 đến R8 của đề bài 3 và ba mini-app nghiệp vụ. Các mục ngoài phạm vi:

| Ngoài phạm vi | Lý do |
|---|---|
| Thanh toán trong mini-app | Đề bài không yêu cầu. Kéo theo quy định về trung gian thanh toán. |
| Chợ mini-app công khai cho người ngoài doanh nghiệp | Đề bài chỉ nói tới mini-app của các đội trong một doanh nghiệp. |
| Nhiều công ty dùng chung một hệ thống | Đề bài nói về một doanh nghiệp. Tách dữ liệu theo công ty làm đổi mọi bảng và mọi luật phân quyền. |
| Phát hành thử hoặc phát hành dần cho một nhóm | Phải cho hai bản cùng chạy, sửa luật chọn bản, thống kê và cách quay lại. Có cách thay thế ở QD-06. |
| Chạy thử mini-app để kiểm hành vi | Đề bài chỉ yêu cầu phân tích tĩnh. |
| AI Agent tự phê duyệt hoặc tự sửa mã | Đề bài giao quyết định cho người duyệt. |
| Mini-app viết bằng mã native | Mini-app chỉ dùng HTML, CSS và JavaScript. |
| Xoá mini-app, chuyển mini-app sang đội khác | Thêm thành viên mới vào đội cũ là mini-app vẫn có người lo (QD-91). |
| Chuyển tiền thật khi hoàn ứng | Mini-app chỉ ghi nhận kế toán đã chi. |

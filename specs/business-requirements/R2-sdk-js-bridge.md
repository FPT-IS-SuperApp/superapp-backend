---
id: R2
sheet: [YC-06, SD-01, SD-02, SD-03, SD-04]
---

# R2. SDK và JS bridge

## Vấn đề

*Đề xuất, chưa duyệt.*

Mini-app cần camera, thông báo và thông tin người dùng. Nếu gọi thẳng vào máy thì người dùng không biết dữ liệu của mình đi đâu.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Đội phát triển: có một bộ hàm và tài liệu để dùng tính năng của máy.
- Người dùng: biết mini-app xin gì, để làm gì, và tắt lại được.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Cả 7 đường gọi tắt ở AC-03.11 cho kết quả đúng như AC đó ghi.
- Người ngoài nhóm làm theo tài liệu và chạy được mini-app đầu tiên (FR-2.7).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** ba quyền trong `specs/mini-app-package.md`, hộp hỏi, trang thông tin mini-app, token danh tính, thông báo.
- **Không gồm:** thanh toán trong mini-app.

FR-2.7 không có mã AC, kiểm theo cột "Tiêu chí nghiệm thu" của bảng dưới.

## Yêu cầu chức năng

FR-2.24 chưa có việc trong sheet.

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-2.1 | Mini-app chỉ dùng tính năng của app chủ qua JS bridge. | Không có đường gọi nào khác từ WebView tới mã native. Thử đủ 7 đường ở AC-03.11.<br>AC-03.11 | Đề bài |
| FR-2.2 | JS bridge kiểm quyền ở mỗi lần gọi. | Quyền không có trong bản đã duyệt thì lời gọi bị từ chối kèm mã lỗi.<br>AC-03.8 | Đề bài |
| FR-2.3 | App hỏi người dùng trước lần đầu một mini-app dùng camera hoặc thông báo. | Đồng ý ở mini-app A không có tác dụng với mini-app B.<br>AC-03.1, AC-03.2 | Đề xuất |
| FR-2.4 | SDK trả thông tin cơ bản của người dùng: mã, tên hiển thị, nhóm. | Kết quả không chứa token đăng nhập.<br>AC-03.3 | Đề bài, phần trường dữ liệu là đề xuất |
| FR-2.5 | SDK cho mini-app chụp ảnh bằng camera. | Có ví dụ gọi và ví dụ xử lý khi bị từ chối quyền.<br>AC-03.4 | Đề bài |
| FR-2.6 | SDK cho mini-app gửi thông báo trên máy của người dùng. | Có ví dụ gọi và ví dụ xử lý khi bị từ chối quyền.<br>AC-03.10 | Đề bài |
| FR-2.7 | Nhóm giao hai mini-app mẫu và tài liệu SDK. | Hai mini-app dùng ít nhất hai quyền khác nhau. Một người ngoài nhóm làm theo tài liệu và chạy được mini-app đầu tiên. Hai mini-app mẫu là Hoàn ứng chi phí và Nghỉ phép. | Kế hoạch |
| FR-2.8 | Khi mini-app đọc thông tin người dùng lần đầu, app chủ phải hỏi người dùng trước khi trả kết quả. | AC-03.3 | QD-27 |
| FR-2.9 | Khi hỏi quyền, app chủ phải hiện tên mini-app, tên đội phát triển, tính năng hoặc loại dữ liệu, lý do xin quyền, và chỗ tắt quyền. | AC-03.1 | QD-37, Luật 91/2025 Điều 9 |
| FR-2.10 | Khi phiên bản đang chạy có lý do xin quyền khác với lý do ở lựa chọn đã lưu, sau khi bỏ khoảng trắng và dấu câu, kể cả lựa chọn từ chối, app chủ phải hỏi lại ở lần dùng kế tiếp. | AC-03.5, AC-03.14, AC-03.21 | QD-37, QD-47 |
| FR-2.11 | Khi người dùng chọn đồng ý, từ chối, bật hoặc tắt một quyền, hệ thống phải lưu trên máy chủ: người dùng, mini-app, quyền, lý do đã hiện, phiên bản, lựa chọn, thời điểm. | AC-03.9, AC-12.2 | QD-38 |
| FR-2.12 | Khi người dùng tắt một quyền, app chủ phải từ chối mọi lời gọi dùng quyền đó của mini-app ngay trên máy, kể cả khi mất mạng. | AC-12.1, AC-12.3 | QD-26, QD-55 |
| FR-2.13 | Nếu người dùng đóng hộp hỏi mà không chọn, thì app chủ phải từ chối lời gọi và không hỏi lại quyền đó tới lần mở mini-app sau. | AC-03.7 | QD-37, QD-47 |
| FR-2.14 | Trong lúc lựa chọn đã lưu cho một quyền là từ chối hoặc tắt, và lý do không đổi, app chủ phải trả mã lỗi cho lời gọi mà không hiện hộp hỏi. | AC-03.6, AC-03.21 | QD-47 |
| FR-2.15 | App chủ phải có trang thông tin cho mỗi mini-app, hiện các quyền, lý do, lựa chọn hiện tại, thời điểm chọn và danh sách domain. | AC-12.4, AC-12.7 | QD-26 |
| FR-2.16 | Khi người dùng bật lại một quyền ở trang thông tin, app chủ phải coi đó là một lần đồng ý mới với lý do hiện hành. | AC-12.2 | QD-26 |
| FR-2.17 | Khi mini-app xin token danh tính, hệ thống phải kiểm quyền user.profile như mọi lời gọi khác, rồi cấp một token có hạn 5 phút chỉ dùng cho mini-app đó. Nếu người dùng không còn thuộc nhóm nào của phiên bản đang chạy, hoặc phiên bản đó đã bị thu hồi, thì từ chối. Tài khoản bị khoá hoặc phiên đăng nhập hết hiệu lực thì cũng từ chối. | AC-03.12, AC-03.13, AC-03.19, AC-03.20, AC-03.22 | QD-62, QD-57 |
| FR-2.18 | Nếu không lưu được lựa chọn đồng ý lên máy chủ, thì app chủ phải không thực hiện tính năng và trả mã lỗi "chưa lưu được lựa chọn". | AC-03.15 | QD-38 |
| FR-2.19 | Nếu hệ điều hành từ chối quyền, thì app chủ phải trả mã lỗi khác với mã lỗi khi người dùng từ chối mini-app. | AC-03.16 | FR-2.5 |
| FR-2.20 | Khi mở mini-app hoặc hỏi trạng thái, app chủ phải gửi trước các lựa chọn quyền còn chờ của đúng người đang đăng nhập, rồi mới nhận lựa chọn mới nhất từ máy chủ. | AC-01.7, AC-12.3, AC-12.6 | QD-55 |
| FR-2.21 | SDK phải chỉ nhận lời gọi từ trang nằm trong gói, lúc mini-app đang ở nền trước. | AC-03.17 | QD-85 |
| FR-2.22 | Khi mini-app gọi chụp ảnh, app chủ phải mở màn hình camera của app và chỉ trả ảnh sau khi người dùng bấm chụp. | AC-03.18 | QD-85 |
| FR-2.23 | Nếu máy không có mạng khi người dùng bật một quyền, thì app chủ phải không bật và báo cần kết nối. | AC-12.5 | QD-55 |
| FR-2.24 | Khi máy chủ của một mini-app gửi thông báo qua nền tảng, hệ thống phải chuyển tới máy của người nhận, kể cả khi app chủ đang đóng. Nếu phiên bản đang phát hành không khai quyền notification, người nhận không thuộc nhóm được cấp, hoặc chưa đồng ý hay đã tắt quyền, thì hệ thống phải không gửi và trả cùng một mã lỗi. | Gồm cả khi người dùng vuốt tắt app. Người dùng bấm "Buộc dừng" trong cài đặt Android thì phải mở lại app mới nhận tiếp. Mã lỗi chung để máy chủ mini-app không suy ra được lựa chọn quyền của từng người (QD-88).<br>AC-03.23, AC-03.24 | Bản Word (FR-2.8 cũ) |
| FR-2.25 | Khi người dùng đăng xuất, hoặc khi người khác đăng nhập trên máy, hệ thống phải ngừng gửi thông báo của người trước tới máy đó. Trong lúc máy chưa có mạng để báo máy chủ, app chủ phải bỏ thông báo không dành cho người đang đăng nhập. | AC-03.25 | Rà ngoại lệ |
| FR-2.26 | Khi người dùng bấm một thông báo, app chủ phải mở đúng mini-app đã gửi. Nếu chưa đăng nhập thì đăng nhập trước. Nếu mini-app đã bị gỡ hoặc thu hồi thì báo lý do như FR-1.8. | AC-03.26 | Rà ngoại lệ |
| FR-2.27 | Khi máy chủ của một mini-app gọi API gửi thông báo, hệ thống phải kiểm khoá gửi thông báo riêng của mini-app đó. Nếu khoá sai, đã thu hồi hoặc của mini-app khác, thì từ chối. | Khoá chỉ nằm ở máy chủ của mini-app, không nằm trong gói.<br>AC-03.27 | Tham khảo sản phẩm thật: WeChat |
| FR-2.28 | Nếu tài khoản người nhận bị khoá, hoặc mini-app không còn phiên bản đang phát hành, thì hệ thống phải không gửi thông báo và trả mã lỗi chung ở FR-2.24. | Có hiệu lực ngay khi gỡ hoặc thu hồi. Với tài khoản bị khoá thì tính từ lúc nền tảng biết.<br>AC-03.28, AC-17.11 | Tham khảo sản phẩm thật: Microsoft Teams |

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]

> [MÂU THUẪN: MT-13. FR-2.7 đòi hai mini-app mẫu là Hoàn ứng chi phí và Nghỉ phép. QD-79 để Nghỉ phép sau 31/03/2027, CH-07 chưa chọn mini-app thay thế.]

> [MÂU THUẪN: MT-17. QD-64 (đã chốt) để mini-app mẫu ở repo thứ tư. Change demo-local của superapp-web đặt mini-app hoàn ứng ở miniapps/reimbursement trong superapp-web.]

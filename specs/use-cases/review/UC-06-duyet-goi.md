---
id: UC-06
context: review
requirements: [R7]
stories: [S43, S44, S45, S46, S66, S67, S68]
repos: [backend, web]
---

# UC-06 Duyệt gói

**Actor:** Người duyệt

## Điều kiện trước

- Phiên bản ở "Chờ duyệt".
- Người duyệt không thuộc đội sở hữu ở bất kỳ lúc nào từ khi gói được tải lên.

## Luồng chính

1. Người duyệt mở danh sách chờ duyệt và chọn một phiên bản.
2. CMS hiện tên, biểu tượng, đội phát triển, báo cáo, phần chưa kiểm được, bảng so quyền, lý do, domain với bản đang phát hành, và các bản không qua của cả đội.
3. Người duyệt mở mã tại vị trí của từng phát hiện.
4. Người duyệt xử lý từng phát hiện mức Cao: "báo nhầm" hoặc "chấp nhận rủi ro", kèm lý do.
5. Người duyệt bấm phê duyệt.
6. Hệ thống kiểm điều kiện, lưu quyết định và chuyển phiên bản sang "Đã duyệt".

## Luồng thay thế

- **A1.** Từ chối: người duyệt ghi lý do và bấm từ chối. Không cần xử lý từng phát hiện. Phiên bản sang "Bị từ chối".
- **A2.** Kiểm lại: người duyệt ghi lý do và bấm kiểm lại. Phiên bản về "Đang kiểm tra". Có báo cáo mới thì xử lý phát hiện lại từ đầu, gồm cả phát hiện mức Cao của báo cáo trước mà báo cáo mới không có.
- **A3.** Có phần AI chưa kiểm được: muốn phê duyệt, người duyệt xác nhận đã tự đọc từng file trong danh sách và ghi lý do.
- **A4.** Bí mật ghi cứng do công cụ quét tìm thấy: hai lựa chọn là "báo nhầm" và "bí mật thật". Chọn "bí mật thật" thì không đổi lại được. Phiên bản chỉ còn bị từ chối hoặc được đội rút.
- **A5.** Mini-app chưa có bản đang phát hành: bảng so ghi "chưa có bản để so", mọi quyền và domain được đánh dấu là mới.

## Luồng lỗi

- **E1.** Người duyệt thuộc hoặc từng thuộc đội sở hữu trong thời gian xét: xem được báo cáo, không ra quyết định, không xử lý phát hiện, không yêu cầu kiểm lại được.
- **E2.** Còn phát hiện mức Cao chưa xử lý, hoặc file chưa xác nhận: không phê duyệt được, CMS liệt kê những gì còn thiếu.
- **E3.** Thiếu lý do hoặc lý do dưới 10 ký tự: hệ thống không nhận.
- **E4.** Phiên bản đã đổi trạng thái hoặc có báo cáo mới từ lúc mở trang: hệ thống không nhận, yêu cầu tải lại.
- **E5.** Mọi người duyệt đều thuộc đội sở hữu: CMS báo quản trị viên. Quản trị viên cấp vai trò người duyệt cho người ngoài đội.

## Kết quả

Có một quyết định gắn với người duyệt, thời điểm, lý do, báo cáo đã xem, cách xử lý từng phát hiện và file đã xác nhận. Lý do có khi FR-7.3 bắt buộc. Người duyệt chịu trách nhiệm về quyết định đó.

## Log

- Người duyệt và thời điểm
- Quyết định, lý do và báo cáo đã xem
- Từng lần đánh dấu phát hiện, file đã xác nhận

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-06.1 | Chi là người duyệt và thuộc đội sở hữu X, gói do Bình cùng đội tải lên | X 1.2.0 đủ mọi điều kiện khác ở CT-07. Chi gọi API phê duyệt, từ chối, kiểm lại, xử lý phát hiện | Cả bốn bị từ chối với mã lỗi "thuộc đội sở hữu" | FR-7.7 |
| AC-06.2 | Như trên, nhưng Chi rời đội sau khi gói được tải lên | Chi phê duyệt | Bị từ chối với cùng mã lỗi | FR-7.7 |
| AC-06.3 | Báo cáo có 2 phát hiện mức Cao của AI, đã xử lý 1 | Người duyệt phê duyệt | Bị từ chối, CMS chỉ ra phát hiện còn lại | FR-7.8 |
| AC-06.4 | Như trên, người duyệt đánh dấu cả 2 là "báo nhầm" kèm lý do | Người duyệt phê duyệt | Phiên bản sang "Đã duyệt". AI không chặn được | FR-7.8, FR-7.3 |
| AC-06.5 | Công cụ quét tìm thấy một API key | Gọi API xử lý phát hiện đó với giá trị "chấp nhận rủi ro" | Bị từ chối | FR-7.9 |
| AC-06.6 | Phát hiện đó đã được đánh dấu "bí mật thật" | Người duyệt phê duyệt | Bị từ chối. Từ chối phiên bản thì được | FR-7.9 |
| AC-06.7 | Báo cáo liệt kê 3 file chưa kiểm được, người duyệt xác nhận 2 | Người duyệt phê duyệt | Bị từ chối, CMS chỉ ra file còn lại. Xác nhận đủ 3 và ghi lý do thì được | FR-7.11 |
| AC-06.8 | Người duyệt mở trang từ chối | Bấm từ chối với lý do trống, lý do có 9 ký tự khác khoảng trắng, rồi lý do có 10 | Hai lần đầu không được nhận, lần thứ ba được nhận | FR-7.3 |
| AC-06.9 | X 1.0 đang phát hành có quyền user.profile. X 1.1 thêm camera, thêm api.la.com, bỏ api.cu.com, đổi lý do của user.profile | Người duyệt mở X 1.1 | Bảng so ghi đúng: thêm camera, thêm api.la.com, bớt api.cu.com, lý do cũ và mới của user.profile | FR-7.12 |
| AC-06.10 | Hai người duyệt cùng mở X 1.2.0 | Người thứ nhất từ chối, người thứ hai phê duyệt | Quyết định thứ hai bị từ chối, phiên bản ở "Bị từ chối" | FR-3.17 |
| AC-06.11 | X 1.2.0 đang "Chờ duyệt", đã xử lý 1 phát hiện | Người duyệt ghi lý do và bấm kiểm lại | Phiên bản về "Đang kiểm tra". Sau đó có 2 báo cáo, báo cáo mới chưa có phát hiện nào được xử lý | FR-7.13, FR-7.14 |
| AC-06.12 | X 1.2.0 vừa được phê duyệt | Mở lịch sử, rồi thử sửa và xoá dòng đó qua API | Có đủ các mục ở phần kết quả sau. Không sửa, không xoá được | FR-7.4 |
| AC-06.13 | Có 2 phiên bản chờ duyệt | Người duyệt mở danh sách, bấm vào một phát hiện | Danh sách hiện số phát hiện theo mức độ và phần chưa kiểm được. Bấm vào thì thấy đúng file và dòng, mã hiện dạng văn bản | FR-7.1, FR-7.2 |
| AC-06.14 | Chi là người duyệt và thuộc đội Alpha, tự tải X 1.3.0 lên, phiên bản đủ mọi điều kiện khác | Chi phê duyệt | Bị từ chối | FR-7.5 |
| AC-06.15 | Một phát hiện của X 1.2.0 đã được đánh dấu "bí mật thật" | Người duyệt khác bấm kiểm lại, rồi đổi dấu thành "báo nhầm" | Cả hai bị từ chối | FR-7.9 |
| AC-06.16 | Báo cáo 1 có một phát hiện mức Cao của AI. Đã kiểm lại, báo cáo 2 không có phát hiện đó | Người duyệt phê duyệt ngay | Bị từ chối, CMS chỉ ra phát hiện được chép từ báo cáo 1 | FR-7.14 |
| AC-06.17 | Người duyệt A đánh "báo nhầm", người duyệt B đổi thành "chấp nhận rủi ro" rồi phê duyệt | Mở lịch sử duyệt | Có cả hai lần đánh dấu với tên, thời điểm, lý do của A và B, và quyết định của B | FR-7.16 |
| AC-06.18 | Đội Alpha có X 1.1 bị đánh "bí mật thật" rồi được rút không ghi lý do, và mini-app Y 1.0 bị từ chối. X 1.3 đang chờ duyệt | Người duyệt mở X 1.3 | Thấy Y 1.0 kèm lý do, và X 1.1 kèm dấu "bí mật thật". Mở được báo cáo của cả hai. Y 1.0 đứng trước | FR-7.15 |
| AC-06.19 | X đăng ký tên "Nghỉ phép" thuộc đội Alpha | Người duyệt mở X 1.3 | Thấy tên, mô tả, biểu tượng lưu trong CMS và tên đội Alpha | FR-7.17 |
| AC-06.20 | X 1.3 không có phát hiện mức Cao, mọi file đã được kiểm | Người duyệt phê duyệt, không ghi lý do | Thành công | FR-7.3 |
| AC-06.21 | Người duyệt mở X 1.3 khi báo cáo 1 là mới nhất. Người khác kiểm lại, đã có báo cáo 2 | Người duyệt gửi quyết định dựa trên báo cáo 1 | Bị từ chối, CMS yêu cầu tải lại | FR-7.14, FR-3.17 |
| AC-06.22 | Báo cáo 1 có hai phát hiện mức Cao ở app.js: user_data_leak dòng 40, other dòng 90. Báo cáo 2 có user_data_leak dòng 43 và other dòng 90 mức Trung bình | Người duyệt mở báo cáo 2 | Phải xử lý đúng hai phát hiện mức Cao: user_data_leak dòng 43, và other dòng 90 chép từ báo cáo 1 | FR-7.14 |
| AC-06.23 | Báo cáo 1 có một phát hiện mức Cao. Kiểm lại hai lần, báo cáo 2 và 3 đều không có | Người duyệt mở báo cáo 3 | Phát hiện của báo cáo 1 vẫn có và chưa xử lý | FR-7.14 |
| AC-06.24 | X 1.3 đang chờ duyệt. Mọi người duyệt đều thuộc đội sở hữu X | Quản trị viên mở CMS, cấp vai trò người duyệt cho An ngoài đội | Trước đó CMS có cảnh báo tên X 1.3. An duyệt được, cảnh báo mất | FR-7.18 |

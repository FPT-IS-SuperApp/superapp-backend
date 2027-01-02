---
id: R7
sheet: [YC-04, YC-07, AG-06]
---

# R7. Giao diện duyệt

## Vấn đề

*Đề xuất, chưa duyệt.*

Quyết định duyệt cần một người chịu trách nhiệm, có đủ căn cứ và có dấu vết.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Người duyệt: thấy báo cáo, mã và phần thay đổi trên một trang.
- Đội phát triển: thấy lý do khi bị từ chối.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Không quyết định nào thiếu một trong các mục ở FR-7.4.
- Người của đội sở hữu không duyệt được gói của đội mình, kể cả khi đã rời đội (AC-06.1, AC-06.2).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** danh sách chờ, báo cáo, xem mã, xử lý phát hiện, phê duyệt, từ chối, kiểm lại.
- **Không gồm:** hai người cùng duyệt một phiên bản (QD-10).

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-7.1 | Người duyệt thấy danh sách phiên bản đang chờ duyệt. | Danh sách hiện số phát hiện theo mức độ và phần chưa kiểm được.<br>AC-06.13 | Đề xuất |
| FR-7.2 | Người duyệt xem báo cáo và mở mã tại vị trí của phát hiện. | Bấm vào một phát hiện thì thấy đúng file và dòng.<br>AC-06.13 | Đề bài, phần mở mã là đề xuất |
| FR-7.3 | Người duyệt phê duyệt hoặc từ chối. | Phải có lý do khi từ chối, khi phê duyệt gói có phát hiện mức Cao, và khi phê duyệt gói chưa kiểm được hết. Với phát hiện mức Cao, lý do ghi cho từng phát hiện (FR-7.8). Lý do có ít nhất 10 ký tự, không tính khoảng trắng.<br>AC-06.4, AC-06.8, AC-06.20 | Đề bài, phần bắt buộc lý do lúc phê duyệt là đề xuất |
| FR-7.4 | CMS lưu lịch sử kiểm duyệt. | Mỗi lần duyệt có người duyệt, thời điểm, quyết định, lý do và báo cáo tại thời điểm đó. Không ai sửa được từ CMS.<br>AC-06.12 | Đề bài |
| FR-7.5 | Người duyệt không duyệt được gói do chính mình tải lên. | API từ chối, kể cả khi tài khoản có cả hai vai trò.<br>AC-06.14 | Đề xuất |
| FR-7.6 | Đội phát triển xem được quyết định, lý do và báo cáo của gói mình. | Gói bị từ chối thì đội thấy lý do và gợi ý khắc phục trên CMS.<br>AC-04.8 | Kế hoạch |
| FR-7.7 | Nếu người duyệt thuộc đội sở hữu mini-app ở bất kỳ lúc nào từ khi gói được tải lên, thì hệ thống phải từ chối mọi thao tác duyệt của người đó trên phiên bản này. | AC-06.1, AC-06.2 | QD-10, QD-22 |
| FR-7.8 | Nếu còn phát hiện mức Cao chưa được đánh dấu "báo nhầm" hoặc "chấp nhận rủi ro" kèm lý do, thì hệ thống phải từ chối phê duyệt và liệt kê các phát hiện đó. | AC-06.3, AC-06.4 | QD-13 |
| FR-7.9 | Khi người duyệt xử lý một bí mật do công cụ quét tìm thấy, hệ thống phải chỉ nhận "báo nhầm" hoặc "bí mật thật". Đã có "bí mật thật" thì hệ thống phải từ chối phê duyệt, kiểm lại và đổi dấu đó. | AC-06.5, AC-06.6, AC-06.15 | QD-14, QD-80 |
| FR-7.10 | Trong lúc phiên bản chưa có báo cáo với phần quét tĩnh đầy đủ, hệ thống phải từ chối phê duyệt. | AC-05.10 | QD-15 |
| FR-7.11 | Nếu báo cáo có file AI chưa kiểm được, thì hệ thống phải từ chối phê duyệt cho tới khi người duyệt xác nhận đã tự đọc từng file và ghi một lý do chung. | AC-06.7 | QD-15 |
| FR-7.12 | Khi người duyệt mở một phiên bản, CMS phải hiện quyền, lý do xin quyền và domain nào thêm, bớt hoặc đổi so với bản đang phát hành. | AC-06.9 | QD-25 |
| FR-7.13 | Khi người duyệt yêu cầu kiểm lại một phiên bản "Chờ duyệt" kèm lý do, hệ thống phải chuyển phiên bản về "Đang kiểm tra" và giữ báo cáo cũ. | AC-06.11 | QD-41, QD-52 |
| FR-7.14 | Khi có báo cáo mới, hệ thống phải coi mọi phát hiện là chưa xử lý, mọi file là chưa xác nhận, và chỉ nhận quyết định gắn với báo cáo mới nhất. Phát hiện mức Cao ở mọi báo cáo trước được chép sang nếu báo cáo mới không có phát hiện mức Cao cùng mã loại, cùng file, lệch không quá 5 dòng. | AC-06.11, AC-06.16, AC-06.21, AC-06.22, AC-06.23 | QD-52 |
| FR-7.15 | Khi người duyệt mở một phiên bản, CMS phải liệt kê các phiên bản không hợp lệ, đã rút, bị từ chối, đã thu hồi của mọi mini-app cùng đội, kèm lý do, báo cáo và dấu đã đánh nếu có. Bản bị từ chối và bị thu hồi xếp trước. | AC-06.18 | QD-90 |
| FR-7.16 | Khi người duyệt đánh dấu một phát hiện, hệ thống phải lưu người, thời điểm, dấu và lý do. Lần đánh dấu sau không ghi đè lần trước. | AC-06.17 | QD-13, RR-05 |
| FR-7.17 | Khi người duyệt mở một phiên bản, CMS phải hiện tên, mô tả, biểu tượng lưu trong CMS và tên đội phát triển. | AC-06.19 | QD-84 |
| FR-7.18 | Nếu mọi người duyệt đang hoạt động đều bị FR-7.7 chặn với một phiên bản "Chờ duyệt", thì CMS phải báo quản trị viên rằng phiên bản không có ai duyệt được. | Quản trị viên cấp vai trò người duyệt cho người ngoài đội (FR-3.22). Không bỏ qua luật cùng đội.<br>AC-06.24 | Rà ngoại lệ |

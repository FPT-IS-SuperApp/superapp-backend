---
id: R9
sheet: []
---

# R9. App con và máy chủ lưu đơn

## Vấn đề

*Đề xuất, chưa duyệt.*

Nền tảng cần dịch vụ thật để chứng minh luồng từ nộp gói tới sử dụng. Hoàn ứng, nghỉ phép và duyệt đơn là việc nhân viên hay gặp.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Nhân viên: gửi và theo dõi đơn trên điện thoại.
- Quản lý, quản lý cấp trên, kế toán: xử lý đơn đúng lượt của mình.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Gửi lại khi rớt mạng không sinh đơn thứ hai (AC-16.3).
- Không ai tự duyệt hoặc tự xác nhận đơn của mình (AC-17.4, AC-17.5, AC-18.3).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** ba mini-app Hoàn ứng chi phí, Nghỉ phép, Duyệt đơn và máy chủ lưu đơn.
- **Không gồm:** chuyển tiền thật khi hoàn ứng.

R9 do nhóm đề xuất, không có trong đề bài.

## Yêu cầu chức năng

Cả R9 chưa có việc trong sheet.

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-9.1 | Nhân viên gửi được đơn hoàn ứng gồm ảnh hoá đơn, ngày hoá đơn, số tiền và lý do. Đơn lưu trên máy chủ dùng chung cho ba mini-app. | Từ chối quyền camera thì vẫn nhập tay và gửi được. Ngày hoá đơn không được sau hôm nay. Mất mạng thì giữ nội dung đã nhập.<br>AC-16.1, AC-16.2 | Nhóm đề xuất |
| FR-9.2 | Nhân viên xem được trạng thái đơn hoàn ứng: chờ quản lý, chờ kế toán, đã chi, bị từ chối, đã huỷ. | Trạng thái khớp với bước xử lý thật và không nhảy bước. Nhân viên chỉ xem được đơn của mình. Đơn bị từ chối thì thấy lý do.<br>AC-16.6, AC-17.2, AC-18.2 | Nhóm đề xuất |
| FR-9.3 | Quản lý duyệt hoặc từ chối đơn của nhân viên phòng mình trong mini-app Duyệt đơn. Đơn của quản lý do nhóm quản lý cấp trên duyệt. Đơn quá hạn thì theo FR-9.15. | Từ chối đơn phải có lý do. Người ngoài hai nhóm này không thấy mini-app Duyệt đơn.<br>AC-17.1, AC-17.2, AC-17.3, AC-17.4, AC-17.8, AC-19.1 | Nhóm đề xuất |
| FR-9.4 | Kế toán xác nhận đã chi, hoặc từ chối kèm lý do, với đơn hoàn ứng đã được duyệt. | Đơn chưa được duyệt thì không xác nhận được. Hệ thống chỉ ghi nhận, không chuyển tiền.<br>AC-18.1, AC-18.2 | Nhóm đề xuất |
| FR-9.5 | Khi đơn đổi trạng thái do người khác xử lý, hệ thống phải gửi cho người gửi đơn đúng một thông báo qua FR-2.24. | Thông báo không hiện số tiền hay lý do nghỉ. Không gửi được thông báo thì trạng thái đơn vẫn đổi.<br>AC-17.1, AC-17.7, AC-18.1 | Nhóm đề xuất |
| FR-9.6 | Nếu một người duyệt hoặc xác nhận đơn của chính mình, thì hệ thống phải từ chối. | Đơn của người trong nhóm quản lý cấp trên do một thành viên khác của nhóm đó duyệt.<br>AC-17.4, AC-17.5, AC-18.3 | Nhóm đề xuất |
| FR-9.7 | Nhân viên gửi được đơn nghỉ phép gồm ngày bắt đầu, ngày kết thúc và lý do, rồi theo dõi kết quả. | Ngày kết thúc trước ngày bắt đầu thì báo lỗi. Đơn có bốn trạng thái: chờ duyệt, đã duyệt, bị từ chối, đã huỷ. Mini-app không xin quyền camera.<br>AC-19.1, AC-19.2 | Nhóm đề xuất |
| FR-9.8 | Khi mini-app gửi lại một đơn có mã gửi đã nhận, máy chủ lưu đơn phải trả về đơn cũ và không tạo đơn mới. | Mỗi lần soạn đơn có một mã gửi riêng, giữ nguyên khi gửi lại.<br>AC-16.3 | Rà ngoại lệ |
| FR-9.9 | Nếu trạng thái đơn đã đổi từ lúc người xử lý mở đơn, thì máy chủ lưu đơn phải từ chối thao tác sau và báo đơn đã được xử lý. | AC-17.6, AC-18.4 | Rà ngoại lệ |
| FR-9.10 | Khi nhận đơn, máy chủ lưu đơn phải lưu phòng của người gửi tại lúc đó và dùng phòng này để chọn người duyệt. Nếu phòng không có quản lý thì nhóm quản lý cấp trên duyệt. | Người gửi chuyển phòng sau khi gửi thì đơn vẫn do phòng cũ duyệt. Quản lý rời phòng thì mất quyền ngay.<br>AC-16.7, AC-16.8 | Rà ngoại lệ |
| FR-9.11 | Nếu số tiền không phải số nguyên lớn hơn 0, hoặc ảnh hoá đơn không phải JPEG hay PNG hoặc quá 10 MB, thì hệ thống phải không nhận đơn và ghi rõ trường sai. | Kiểm ở cả mini-app và máy chủ. Giới hạn 10 MB là đề xuất.<br>AC-16.4 | Rà ngoại lệ |
| FR-9.12 | Khi người gửi huỷ đơn đang chờ quản lý, máy chủ lưu đơn phải chuyển đơn sang "đã huỷ". Đơn đã được duyệt hoặc từ chối thì không huỷ được, trừ đơn nghỉ phép ở FR-9.16. | Muốn sửa đơn thì huỷ rồi gửi đơn mới.<br>AC-16.5, AC-19.4 | Rà ngoại lệ |
| FR-9.13 | Nếu đơn nghỉ phép trùng ngày với đơn chờ duyệt hoặc đã duyệt của cùng người, thì máy chủ lưu đơn phải từ chối và ghi đơn bị trùng. | AC-19.3 | Rà ngoại lệ |
| FR-9.14 | Khi một đơn tới lượt người xử lý, hệ thống phải gửi cho mỗi người xử lý được đơn đó đúng một thông báo qua FR-2.24. | Đơn mới thì báo người duyệt. Đơn sang "chờ kế toán" thì báo nhóm kế toán. Không báo cho chính người gửi đơn. Thông báo không hiện số tiền hay lý do nghỉ.<br>AC-17.9, AC-18.5 | Tham khảo sản phẩm thật: Zoho Expense |
| FR-9.15 | Nếu một đơn chờ quản lý đủ 3 ngày làm việc, thì hệ thống phải nhắc quản lý một lần, báo nhóm quản lý cấp trên và cho nhóm đó duyệt đơn. | Đếm từ ngày sau ngày gửi, thứ Hai tới thứ Sáu, chưa trừ ngày lễ. Quản lý vẫn duyệt được, ai xử lý trước thì có hiệu lực (FR-9.9). 3 ngày là con số đề xuất.<br>AC-17.10 | Tham khảo sản phẩm thật: ServiceNow |
| FR-9.16 | Khi người gửi huỷ đơn nghỉ phép đã duyệt trước ngày bắt đầu nghỉ, máy chủ lưu đơn phải chuyển đơn sang "đã huỷ" và báo người đã duyệt. | Từ ngày bắt đầu nghỉ trở đi thì không tự huỷ được. Tính ngày theo giờ Việt Nam.<br>AC-19.5 | Tham khảo sản phẩm thật: NetSuite |
| FR-9.17 | Khi một kế toán khác mở lại đơn "đã chi" kèm lý do, máy chủ lưu đơn phải chuyển đơn về "chờ kế toán". | Người đã bấm "đã chi" và người gửi đơn không mở lại được. Lịch sử giữ cả lần xác nhận cũ. Đơn do một kế toán gửi thì cần kế toán thứ ba để mở lại.<br>AC-18.6 | Tham khảo sản phẩm thật: Zoho Expense |
| FR-9.18 | Nếu đơn hoàn ứng có ảnh giống hệt ảnh của một đơn khác, hoặc cùng người gửi, ngày hoá đơn và số tiền với một đơn khác, thì hệ thống phải cảnh báo người duyệt và kế toán. | Vẫn nhận đơn. Không so với đơn bị từ chối hoặc đã huỷ. Ảnh so theo mã băm, nên chụp lại hoá đơn thì chỉ bắt được bằng ngày và số tiền. Cảnh báo chỉ ghi mã của đơn kia.<br>AC-16.9 | Tham khảo sản phẩm thật: Zoho Expense, Expensify |
| FR-9.19 | Nếu máy chủ lưu đơn không hỏi được nền tảng về phòng, quản lý hoặc nhóm, thì máy chủ lưu đơn phải từ chối thao tác, giữ nguyên trạng thái đơn và báo thử lại. | Áp dụng cả lúc gửi đơn.<br>AC-16.11 | Tham khảo sản phẩm thật: OWASP |
| FR-9.20 | Nếu ngày bắt đầu nghỉ đã qua không quá 7 ngày, thì máy chủ lưu đơn phải nhận đơn và ghi "nộp sau" cho người duyệt. Quá 7 ngày thì từ chối. | Dành cho trường hợp ốm hoặc việc gấp. 7 ngày là con số đề xuất.<br>AC-19.6 | Tham khảo sản phẩm thật: Vacation Tracker, HR Partner |
| FR-9.21 | Nếu số tiền vượt mức tối đa ghi trong cấu hình, thì hệ thống phải cảnh báo người gửi và người duyệt, nhưng vẫn nhận đơn. | Mức tối đa do công ty đặt. Hệ thống chỉ nhận VND.<br>AC-16.10 | Tham khảo sản phẩm thật: Zoho Expense |
| FR-9.22 | Nếu tài khoản người gửi bị khoá khi đơn còn chờ, thì người duyệt và kế toán vẫn phải xử lý được đơn như bình thường. | Hệ thống không gửi thông báo cho người gửi nữa (FR-2.28).<br>AC-17.11 | Tham khảo sản phẩm thật: SAP Concur |
| FR-9.23 | Máy chủ lưu đơn phải lưu ảnh hoá đơn trong một kho riêng tư trên Cloudflare R2, tách khỏi kho gói, và kiểm quyền mỗi lần xem ảnh. | Không có link công khai. Không lưu được ảnh thì không tạo đơn, báo lỗi và cho gửi lại.<br>AC-16.12, AC-16.13 | Nhóm chốt 01/01/2027 |

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn, không đưa lên dịch vụ nước ngoài.]

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]

> [MÂU THUẪN: MT-4. SRS xếp cả gửi, duyệt và xác nhận chi vào đợt 1. QD-79 chỉ làm gửi và theo dõi đơn trước 31/03/2027.]

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]

> [MÂU THUẪN: MT-15. SRS mục 5.1 xếp duyệt đơn và xác nhận chi vào đợt 1. RR-18 của chính SRS xếp thông báo từ máy chủ vào đợt 3, trong khi AC-17.1, AC-17.9, AC-17.10, AC-18.1, AC-18.5, AC-18.6 và bước 4 của UC-16 đòi có thông báo.]

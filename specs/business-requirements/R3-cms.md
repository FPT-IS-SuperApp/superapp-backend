---
id: R3
sheet: [YC-04, YC-05, YC-07, MB-04, BE-01, BE-02, BE-03, BE-04, BE-07]
---

# R3. CMS quản lý mini-app

## Vấn đề

*Đề xuất, chưa duyệt.*

Gói mini-app đang được kiểm duyệt thủ công. Không có một nơi cho biết bản nào đang chạy, ai đã cho phép.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Đội phát triển: tự nộp gói và theo dõi kết quả.
- Quản trị viên: phát hành, gỡ, thu hồi, quản lý nhóm và vai trò ở một chỗ.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Mọi chuyển trạng thái đi đúng bảng CT-01 đến CT-14.
- Mỗi thao tác ở AC-11.10 thêm đúng một dòng nhật ký.

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** đăng ký, nhận gói, phát hành, thu hồi, nhóm, phòng, đội, vai trò, nhật ký.
- **Không gồm:** phát hành dần cho một nhóm (QD-06), xoá hoặc chuyển đội mini-app (QD-91).

## Yêu cầu chức năng

FR-3.27 chưa có việc trong sheet.

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-3.1 | Hệ thống phân biệt bốn vai trò: quản trị viên, người duyệt, đội phát triển, người dùng. | Gọi thẳng API bằng tài khoản sai vai trò thì bị từ chối.<br>AC-01.4, AC-11.11, AC-14.2 | Kế hoạch |
| FR-3.2 | Đội phát triển đăng ký mini-app với mã, tên, mô tả và biểu tượng. | Hai mini-app không trùng mã. Mã chỉ gồm chữ thường, số và dấu chấm, bắt đầu bằng chữ, không có hai dấu chấm liền nhau, không kết thúc bằng dấu chấm, tối đa 63 ký tự. Tên, mô tả và biểu tượng không đổi được sau khi đăng ký.<br>AC-04.1, AC-04.12, AC-04.14 | Đề bài, QD-68 |
| FR-3.3 | Đội phát triển tải gói .zip lên cho mini-app của mình. | Số phiên bản đã tồn tại thì bị từ chối. Đội khác không tải lên được. Luật so số nằm ở FR-3.19.<br>AC-04.2, AC-04.3 | Đề bài |
| FR-3.4 | CMS liệt kê mọi phiên bản cùng trạng thái, và cho phát hành lại bản cũ đã duyệt. | Chọn lại bản cũ, app chạy bản cũ ở lần mở tiếp theo. Máy chủ lưu mọi phiên bản, kể cả bản đã gỡ hoặc đã thu hồi.<br>AC-07.3, AC-08.6 | Kế hoạch |
| FR-3.5 | Quản trị viên phát hành một phiên bản đã duyệt cho một hoặc nhiều nhóm. | API từ chối phát hành phiên bản chưa duyệt. Quản trị viên thuộc đội làm mini-app được phát hành, sau khi người duyệt ngoài đội đã duyệt.<br>AC-07.1, AC-07.2, AC-07.10, AC-07.12 | Đề bài |
| FR-3.6 | Quản trị viên thu hồi một phiên bản và ghi lý do. | Lý do hiện trong lịch sử của phiên bản. Thu hồi được từ "Đang phát hành" và từ "Đã duyệt".<br>AC-08.1, AC-08.2, AC-08.5, AC-08.7 | Đề bài |
| FR-3.7 | Quản trị viên tạo nhóm và gán người dùng vào nhóm. | Người ngoài nhóm không thấy mini-app và không tải được gói qua API.<br>AC-02.9, AC-02.24, AC-07.4 | Đề bài |
| FR-3.8 | CMS lưu nhật ký tải gói, duyệt, phát hành, thu hồi và đổi quyền. | Mỗi dòng có người làm, thời điểm và đối tượng. Không ai sửa được từ CMS. "Đổi quyền" ở đây là đổi vai trò, không phải người dùng bật tắt quyền của mini-app.<br>AC-07.5, AC-11.10, AC-14.1, AC-14.2 | Đề xuất |
| FR-3.9 | Khi quản trị viên gỡ phát hành một phiên bản kèm lý do, hệ thống phải chuyển phiên bản về "Đã duyệt". | AC-08.3, AC-08.5, AC-08.8 | QD-04, QD-49 |
| FR-3.10 | Trong lúc một phiên bản ở "Đã thu hồi", hệ thống phải từ chối mọi yêu cầu đổi trạng thái của phiên bản đó. | AC-08.2, AC-08.4 | QD-03 |
| FR-3.11 | Khi quản trị viên đổi nhóm của phiên bản đang phát hành, hệ thống phải áp dụng ngay mà không cần duyệt lại, và phải từ chối nếu không còn nhóm nào. | AC-07.4, AC-07.6 | QD-87 |
| FR-3.12 | Nếu mini-app đang có phiên bản ở "Đang kiểm tra", "Kiểm tra lỗi" hoặc "Chờ duyệt", thì hệ thống phải từ chối gói mới của mini-app đó. | AC-04.4 | QD-39 |
| FR-3.13 | Khi thành viên đội sở hữu rút một phiên bản ở "Đang kiểm tra", "Kiểm tra lỗi" hoặc "Chờ duyệt", hệ thống phải chuyển phiên bản sang "Đã rút", dừng pipeline và bỏ mọi kết quả tới sau. | AC-04.4, AC-04.7, AC-04.9, AC-04.10 | QD-02 |
| FR-3.14 | Nếu quản trị viên đổi vai trò của chính mình, thì hệ thống phải từ chối. | AC-11.1 | QD-12 |
| FR-3.15 | Khi một người làm đổi dữ liệu trên CMS hoặc mở mã nguồn của một phiên bản, hệ thống phải ghi nhật ký như FR-3.8, kèm giá trị cũ và mới nếu có. Chuyển trạng thái do hệ thống tự làm thì ghi ở lịch sử phiên bản. | AC-11.2, AC-11.8, AC-11.10, AC-11.13 | QD-12 |
| FR-3.16 | Khi quản trị viên thêm hoặc bớt thành viên của một đội phát triển, hệ thống phải lưu thời điểm vào và ra của người đó. | AC-11.6, AC-11.12 | QD-22 |
| FR-3.17 | Nếu trạng thái phiên bản, báo cáo, bản đang phát hành hoặc danh sách nhóm, vai trò đã đổi từ lúc người dùng mở trang, thì hệ thống phải từ chối yêu cầu và yêu cầu tải lại. Riêng thu hồi chỉ xét trạng thái phiên bản. | AC-06.10, AC-06.21, AC-07.9, AC-08.7, AC-11.3 | QD-89 |
| FR-3.18 | Nếu nhóm người dùng đang được cấp cho bản đang phát hành, hoặc đội còn sở hữu mini-app, thì hệ thống phải từ chối xoá và báo tên mini-app. | AC-11.4, AC-11.5 | QD-50 |
| FR-3.19 | Nếu số phiên bản không có dạng ba số, đã từng dùng, hoặc không lớn hơn mọi bản từng được duyệt của mini-app, thì hệ thống phải từ chối gói. | AC-04.3 | QD-44 |
| FR-3.20 | Khi phát hành một phiên bản, hệ thống phải chuyển bản đang phát hành của cùng mini-app về "Đã duyệt" trong cùng một thao tác. | AC-07.2, AC-07.9 | QD-06 |
| FR-3.21 | Quản trị viên phải tạo, đổi tên và xoá được đội phát triển và nhóm người dùng. | AC-11.8, AC-11.12 | FR-3.7, QD-22 |
| FR-3.22 | Khi quản trị viên thêm hoặc bớt vai trò của người khác, hệ thống phải áp dụng ở lần gọi API kế tiếp của người đó. | AC-11.2 | QD-12 |
| FR-3.23 | Khi khởi động mà không có quản trị viên nào còn hoạt động, hệ thống phải cấp vai trò quản trị viên cho tài khoản ghi trong cấu hình máy chủ, tạo hồ sơ nếu chưa có, và ghi nhật ký. Mỗi giá trị cấu hình chỉ dùng được một lần. | AC-11.9 | QD-83 |
| FR-3.24 | Nếu không ký được gói lúc phát hành, thì hệ thống phải báo lỗi và giữ nguyên trạng thái của mọi phiên bản. | AC-07.8 | SEC-3 |
| FR-3.25 | Nếu một người tự thêm hoặc bớt chính mình khỏi một đội phát triển, thì hệ thống phải từ chối. | AC-11.7 | QD-82 |
| FR-3.26 | Nếu kho gói không nhận được file, thì hệ thống phải báo lỗi, không tạo phiên bản và không tính số phiên bản đó là đã dùng. | AC-04.11 | QD-63 |
| FR-3.27 | Quản trị viên phải gán được mỗi người vào một phòng và gán một hoặc nhiều quản lý cho mỗi phòng. Hệ thống phải cảnh báo khi một phòng không có quản lý, khi nhóm quản lý cấp trên có dưới hai người, hoặc khi nhóm kế toán có dưới hai người. | Máy chủ lưu đơn lấy phòng, quản lý và nhóm từ nền tảng, không lấy từ dữ liệu mini-app gửi lên.<br>AC-11.13, AC-11.14 | Bản Word, rà ngoại lệ |
| FR-3.28 | Nếu một phiên bản không có báo cáo với phần quét tĩnh đầy đủ, thì hệ thống phải từ chối phát hành phiên bản đó. | Có hiệu lực từ khi pipeline chạy ở đợt 2. Phiên bản duyệt tay ở đợt 1 chỉ dùng để thử, phải nộp lại phiên bản mới qua pipeline.<br>AC-07.11 | Rà ngoại lệ |
| FR-3.29 | Thành viên đội sở hữu phải tạo, đổi và thu hồi được khoá gửi thông báo của mini-app trên CMS. Quản trị viên thu hồi được khoá của mọi mini-app. | Khoá chỉ hiện một lần lúc tạo, máy chủ chỉ lưu mã băm. Đổi khoá thì khoá cũ hết hiệu lực ngay. Mọi thao tác ghi vào nhật ký.<br>AC-03.27, AC-04.13 | Tham khảo sản phẩm thật: WeChat |

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nhánh kia là thư mục trên ổ đĩa máy chủ.]

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]

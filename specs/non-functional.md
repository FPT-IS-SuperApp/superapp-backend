# Yêu cầu phi chức năng

Hai mươi yêu cầu này lấy từ v0.1 và dùng tạm, riêng PERF-4, SEC-3 và SEC-4 đã sửa theo QD-97, QD-72 và QD-76. Phần B của SRS, hạn 13/01/2027, sẽ viết lại với con số, điều kiện đo và công cụ đo.

Việc trong sheet: KT-01 đến KT-05, BE-07, BG-01 đến BG-03.

## Performance Requirements

| Mã | Yêu cầu |
|---|---|
| PERF-1 | API danh sách mini-app trả lời nhanh khi có tải. Ngưỡng: 95% yêu cầu xong trong 500 ms, tỷ lệ lỗi dưới 1%. Điều kiện đo: 100 người dùng đồng thời trong 10 phút. |
| PERF-2 | Mini-app đã tải về mở nhanh. Ngưỡng: Dưới 2 giây từ lúc chạm tới lúc hiện màn hình đầu. Điều kiện đo: Máy Android tầm trung, gói 5 MB. |
| PERF-3 | Lần đầu tải và mở mini-app không quá lâu. Ngưỡng: Dưới 6 giây. Điều kiện đo: Gói 5 MB, mạng 20 Mbps. |
| PERF-4 | Báo cáo rủi ro có sớm sau khi tải gói. Ngưỡng: 95% gói xong trong 10 phút, tính từ lúc nộp gói. Riêng bước AI có tối đa 15 phút, gồm mọi lần thử lại. Quá 15 phút thì ghi “chưa kiểm được” (QD-97). Điều kiện đo: Gói 5 MB, không có gói khác xếp hàng. |

## Security Requirements

| Mã | Yêu cầu |
|---|---|
| SEC-1 | Mọi kết nối tới API và CMS dùng HTTPS. Gọi bằng HTTP thì bị chuyển hướng hoặc từ chối. |
| SEC-2 | API kiểm vai trò ở máy chủ cho mọi thao tác. Chạy bộ test gọi từng API bằng cả bốn vai trò. |
| SEC-3 | Hệ thống ký gói khi phát hành. Khoá ký không nằm trong mã nguồn. App nhúng hai khoá công khai: đang dùng và dự phòng. Khi lộ khoá, nhóm chuyển sang khoá dự phòng và ký lại các bản đang phát hành (QD-72), rồi thu hồi khoá đã lộ (FR-1.27). Lệnh thu hồi ký bằng khoá dự phòng. Bản app kế tiếp nhúng một khoá dự phòng mới. Test của FR-1.4, và quét bí mật trong repo. |
| SEC-4 | Worker kiểm duyệt tách khỏi API, không chạy mã trong gói, và chỉ kết nối tới nơi nó cần. Tài khoản database của worker chỉ chuyển được phiên bản từ "Đang kiểm tra" sang "Chờ duyệt", "Không hợp lệ" hoặc "Kiểm tra lỗi" (QD-76, AC-05.31). Thử kết nối từ worker tới một địa chỉ lạ thì bị chặn. CMS hiện mã nguồn dưới dạng văn bản. |
| SEC-5 | App chủ chặn mini-app gọi tới tên miền chưa khai báo. Mini-app mẫu gọi một tên miền lạ thì bị chặn. Chi tiết ở FR-1.23. |
| SEC-6 | Token đăng nhập của app chủ không tới tay mini-app và không vào nhật ký. Token danh tính ở FR-2.17 thì được phép. Tìm token trong nhật ký và trong dữ liệu mà SDK trả về. |
| SEC-7 | CI quét mã ở mỗi pull request. Lỗi mức cao chặn gộp code. |
| SEC-8 | App, API và CMS qua pentest. Có báo cáo, lỗi mức cao đã sửa và kiểm tra lại. |

> [MÂU THUẪN: MT-11. SRS thu hồi khoá ký bị lộ bằng lệnh gửi tới app (FR-1.27, SEC-3, RR-20). QD-72 chỉ bỏ khoá cũ khi ra bản app mới, và chấp nhận app chưa cập nhật còn tin khoá đã lộ.]

## Availability & Reliability

| Mã | Yêu cầu |
|---|---|
| OPS-3 | Việc kiểm tra không mất khi worker dừng giữa chừng. Tắt worker lúc đang kiểm, bật lại thì gói được kiểm tiếp và chỉ có một báo cáo. |
| OPS-4 | Cơ sở dữ liệu và kho gói được sao lưu mỗi ngày và khôi phục được. Khôi phục bản sao lưu vào một môi trường trống trong 4 giờ, mất tối đa 24 giờ dữ liệu. Mở được một mini-app sau khi khôi phục. |

## Scalability & Maintainability

| Mã | Yêu cầu |
|---|---|
| OPS-1 | Môi trường chạy thử tự triển khai lại khi gộp code. Gộp một thay đổi nhỏ và thấy nó trên môi trường chạy thử. |
| OPS-2 | Người ngoài nhóm cài lại được hệ thống theo tài liệu. Một người chưa từng cài làm theo và chạy được. |

- Mở rộng: Đội phát triển ra phiên bản mini-app mới mà không phải sửa hay cập nhật app chủ (FR-1.6).

> [MÂU THUẪN: MT-8. README.md, AGENTS.md và .railway/railway.ts của repo này triển khai bằng Railway. Kiến trúc v0.2 mục 8.2 đặt mọi container trên một máy chạy Docker Compose. CH-05 chưa chốt.]

## Usability

| Mã | Yêu cầu |
|---|---|
| UX-1 | App chủ chạy trên Android 10 trở lên. Chưa làm iOS. Chạy đủ UC-01 tới UC-03 trên ít nhất hai máy thật khác phiên bản Android. |
| UX-2 | App và CMS dùng tiếng Việt. CMS chạy trên Chrome và Edge bản hiện hành. Đi hết các use case trên hai trình duyệt. |
| DOC-1 | Nhóm giao video hướng dẫn cho người dùng, đội phát triển và người duyệt. Một người chưa dùng hệ thống xem video và làm được việc chính của vai trò đó. |
| DOC-2 | Nhóm giao video demo quay trên sản phẩm thật. Video đi hết luồng tải gói, duyệt, phát hành và sử dụng. |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]

## Compliance & Governance

- Nhật ký: Nhật ký thao tác và lịch sử kiểm duyệt chỉ thêm, không sửa được từ CMS (FR-3.8, FR-7.4).
- Quyết định của con người: AI Agent không phê duyệt và không phát hành (FR-6.5).
- Giấy phép: Dùng thành phần bên thứ ba theo đúng giấy phép ở mục 6.5.

> [MÂU THUẪN: MT-18. SEC-7 đòi CI quét mã và chặn gộp khi có lỗi mức cao. CI hiện chưa quét mã. Ruleset `bao-ve-main` (bật 01/01/2027) chỉ đòi một người duyệt, chưa đòi CI xanh, nên CI đỏ vẫn gộp được.]

## Việc phần B phải thêm

- [ ] Hạn mức nộp gói và đăng ký mini-app theo đội.
- [ ] Giới hạn tần suất ghi lượt mở, ghi lỗi và gửi thông báo.
- [ ] Cấm domain dạng \*, địa chỉ IP và localhost.
- [ ] Che dữ liệu người dùng trong nội dung lỗi và che bí mật ở khung xem mã.
- [ ] Chống chèn mã vào CMS từ mọi chuỗi do gói và AI đưa vào.
- [ ] Ghi lại lời gọi API bị từ chối quyền.
- [ ] Thời hạn giữ đơn và ảnh hoá đơn.

---
id: UC-07
context: release
requirements: [R3]
stories: [S23]
repos: [backend, web]
---

# UC-07 Phát hành

**Actor:** Quản trị viên

## Điều kiện trước

- Phiên bản ở "Đã duyệt" và có quyết định phê duyệt.
- Có ít nhất một nhóm người dùng.

## Luồng chính

1. Quản trị viên chọn phiên bản đã duyệt.
2. Quản trị viên chọn một hoặc nhiều nhóm người dùng.
3. Quản trị viên bấm phát hành.
4. Hệ thống kiểm lại quyết định phê duyệt, ký gói và chuyển phiên bản sang "Đang phát hành".
5. Người dùng trong các nhóm thấy mini-app.

## Luồng thay thế

- **A1.** Mini-app đang có bản khác phát hành: bản đó về "Đã duyệt" trong cùng một thao tác. Không có lúc nào có hai bản hoặc không có bản nào.
- **A2.** Quay lại bản cũ: chọn một bản cũ còn "Đã duyệt". Không phải duyệt lại.
- **A3.** Đổi nhóm của bản đang phát hành: thêm hoặc bớt nhóm, không phải duyệt lại, không tạo phiên bản mới. Phải còn ít nhất một nhóm.
- **A4.** Quản trị viên cũng là người đã duyệt: được phát hành. Nhật ký có hai dòng riêng cho duyệt và phát hành.
- **A5.** Quản trị viên thuộc đội sở hữu: được phát hành, vì người duyệt ngoài đội đã duyệt.

## Luồng lỗi

- **E1.** Phiên bản không ở "Đã duyệt": từ chối.
- **E2.** Không chọn nhóm nào: từ chối.
- **E3.** Ký gói lỗi: phiên bản giữ "Đã duyệt", bản đang phát hành không đổi.
- **E4.** Hai quản trị viên phát hành hai bản cùng lúc: thao tác tới trước có hiệu lực, thao tác sau bị từ chối.
- **E5.** Phiên bản không có báo cáo quét tĩnh đầy đủ: từ chối.

## Kết quả

Mini-app có đúng một bản "Đang phát hành", có chữ ký, danh sách nhóm, người phát hành và thời điểm.

## Log

- Người phát hành và thời điểm
- Phiên bản, nhóm và chữ ký

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-07.1 | 8 phiên bản, mỗi bản ở một trạng thái khác "Đã duyệt" | Gọi API phát hành từng bản | Cả 8 bị từ chối, trạng thái không đổi | FR-3.5 |
| AC-07.2 | X 1.0 đang phát hành, X 1.1 đã duyệt | Phát hành 1.1 | 1.1 ở "Đang phát hành", 1.0 ở "Đã duyệt" | FR-3.5, FR-3.20 |
| AC-07.3 | Tiếp theo trên | Phát hành lại 1.0 | Thành công, không qua duyệt lại. Người dùng mở X thì chạy 1.0 | FR-3.4 |
| AC-07.4 | X đang phát hành cho nhóm Nhân sự | Thêm nhóm Kế toán, bớt nhóm Nhân sự | Kế toán thấy X, Nhân sự không thấy X và không tải được gói qua API. Số phiên bản không đổi | FR-3.11, FR-3.7 |
| AC-07.5 | Dung vừa là người duyệt vừa là quản trị viên, không thuộc đội sở hữu X | Dung duyệt rồi phát hành X 1.1 | Thành công. Nhật ký có hai dòng cùng tên Dung, khác hành động và thời điểm | FR-3.8 |
| AC-07.6 | Bản có 2 nhóm đang được cấp | Bớt cả hai nhóm | Bị từ chối | FR-3.11 |
| AC-07.7 | An thuộc nhóm Nhân sự và Kế toán, X chỉ phát hành cho Kế toán | An xem danh sách | An thấy X | FR-1.3 |
| AC-07.8 | X 1.0 đang phát hành, 1.1 đã duyệt, khoá ký bị hỏng | Phát hành 1.1 | Báo lỗi. 1.1 vẫn "Đã duyệt", 1.0 vẫn "Đang phát hành" | FR-3.24 |
| AC-07.9 | X 1.0 đang phát hành, 1.1 và 1.2 đã duyệt | Dung phát hành 1.1 và Giang phát hành 1.2 cùng lúc | Một yêu cầu thành công, yêu cầu kia bị từ chối. X có đúng một bản "Đang phát hành" | FR-3.20, FR-3.17 |
| AC-07.10 | X 1.1 đã duyệt | Phát hành 1.1 mà không chọn nhóm nào | Bị từ chối, trạng thái không đổi | FR-3.5 |
| AC-07.11 | X 1.0 được duyệt tay ở đợt 1, không có báo cáo quét tĩnh. Pipeline đã chạy | Quản trị viên phát hành X 1.0 | Bị từ chối, CMS yêu cầu nộp phiên bản mới | FR-3.28 |
| AC-07.12 | Dung là quản trị viên và thuộc đội sở hữu X. Chi ngoài đội đã duyệt X 1.1 | Dung phát hành X 1.1 | Thành công | FR-3.5 |

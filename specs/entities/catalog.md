# Entity: catalog

Mini-app, đội phát triển, phiên bản và chín trạng thái. UC-04. Trạng thái phiên bản chỉ đổi trong module này, module khác xin đổi qua `app/catalog/public.py`.

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Mini-app | Mã, tên, mô tả, biểu tượng, đội sở hữu, mã băm của khoá gửi thông báo | Mã là duy nhất. |
| Đội phát triển | Tên, thành viên, thời điểm vào và ra | Giữ cả thành viên đã rời đội để kiểm FR-7.7. |
| Phiên bản | Số phiên bản, vị trí gói, mã băm, quyền và lý do, domain, trạng thái | Nội dung gói không đổi sau khi tải lên. |
| Lịch sử trạng thái | Phiên bản, trạng thái cũ và mới, người làm, thời điểm, phần lưu thêm ở mục 2.5 | Chỉ thêm, không sửa. |

## Vòng đời một phiên bản mini-app

```mermaid
flowchart LR
  moi(( )) -->|"tải gói lên<br>CT-01"| checking["Đang kiểm tra"]
  checking -->|"có báo cáo<br>CT-03"| pending["Chờ duyệt"]
  pending -->|"người duyệt cho kiểm lại (mới)<br>CT-09"| checking
  pending -->|"phê duyệt<br>CT-07"| approved["Đã duyệt"]
  approved -->|"phát hành<br>CT-10"| released["Đang phát hành"]
  released -->|"bị thay thế, hoặc gỡ phát hành (mới)<br>CT-11, CT-12"| approved
  checking -->|"hỏng<br>CT-04"| failed["Kiểm tra lỗi (mới)"]
  failed -->|"chạy lại<br>CT-05"| checking
  checking -->|"gói sai cấu trúc<br>CT-02"| invalid[["Không hợp lệ"]]
  checking -->|"đội phát triển rút<br>CT-06"| withdrawn[["Đã rút (mới)"]]
  failed -->|"đội phát triển rút<br>CT-06"| withdrawn
  pending -->|"đội phát triển rút<br>CT-06"| withdrawn
  pending -->|"từ chối kèm lý do<br>CT-08"| rejected[["Bị từ chối"]]
  approved -->|"thu hồi (mới)<br>CT-14"| revoked[["Đã thu hồi"]]
  released -->|"thu hồi<br>CT-13"| revoked
  classDef live fill:#e6f5e9,stroke:#222,color:#111
  classDef final fill:#fff,stroke:#222,color:#111
  class checking,pending,approved,released,failed live
  class invalid,withdrawn,rejected,revoked final
```

Hình 3. Chín trạng thái của một phiên bản. Khung đôi là trạng thái cuối. Nhãn "mới" là so với v0.1.

- Mỗi mini-app có tối đa một phiên bản "Đang phát hành".
- Mỗi mini-app có tối đa một phiên bản ở "Đang kiểm tra", "Kiểm tra lỗi" hoặc "Chờ duyệt".
- Bốn trạng thái cuối là "Không hợp lệ", "Bị từ chối", "Đã rút", "Đã thu hồi". Muốn đi tiếp thì nộp phiên bản mới, số chưa dùng và lớn hơn mọi bản từng được duyệt.
- "Chưa kiểm được" không phải trạng thái. Đó là phần ghi trong báo cáo của một phiên bản "Chờ duyệt".
- Hai người thao tác cùng lúc trên một phiên bản: thao tác tới máy chủ trước có hiệu lực, thao tác sau bị từ chối (FR-3.17).

Mọi dòng dưới đây đều lưu phần chung: phiên bản, trạng thái cũ và mới, người làm (hoặc "hệ thống"), thời điểm theo giờ máy chủ. Cột "Lưu thêm" chỉ ghi phần riêng.

| Mã | Từ → tới | Ai làm | Điều kiện | Lưu thêm | Yêu cầu |
|---|---|---|---|---|---|
| CT-01 | (chưa có) → Đang kiểm tra | Đội phát triển | Là thành viên đội sở hữu. Gói không quá 20 MB. Số phiên bản chưa dùng và lớn hơn mọi bản từng được duyệt. Mini-app không có bản chờ nào khác. | Gói, mã băm, kích thước, số phiên bản | FR-3.3, FR-3.12, FR-3.19 |
| CT-02 | Đang kiểm tra → Không hợp lệ | Pipeline | Gói hỏng, quá giới hạn, sai cấu trúc, có loại file không cho phép, hoặc manifest sai hay lệch. | Danh sách lỗi: loại, file hoặc tên trường | FR-5.2, FR-5.3, FR-5.8, FR-5.12, FR-5.14 |
| CT-03 | Đang kiểm tra → Chờ duyệt | Pipeline | Quét tĩnh xong với mọi file mã. Phần AI xong, hoặc ghi rõ "chưa kiểm được". | Báo cáo: phát hiện, file chưa kiểm được, tên model, phiên bản câu lệnh | FR-6.3, FR-6.7 |
| CT-04 | Đang kiểm tra → Kiểm tra lỗi | Pipeline | Hệ thống hỏng 3 lần trong một lượt kiểm. | Bước hỏng, nội dung lỗi, số lần thử | FR-5.10 |
| CT-05 | Kiểm tra lỗi → Đang kiểm tra | Quản trị viên | Không có điều kiện thêm. | Chỉ phần chung | FR-5.11 |
| CT-06 | Đang kiểm tra, Kiểm tra lỗi, Chờ duyệt → Đã rút | Đội phát triển | Là thành viên đội sở hữu. | Lý do, nếu người rút có ghi | FR-3.13 |
| CT-07 | Chờ duyệt → Đã duyệt | Người duyệt | Không thuộc đội sở hữu từ lúc tải gói. Mọi phát hiện mức Cao đã xử lý. Không có "bí mật thật". Mọi file chưa kiểm được đã xác nhận. Báo cáo là bản mới nhất. | Quyết định, lý do nếu FR-7.3 bắt buộc, báo cáo đã xem, cách xử lý từng phát hiện, file đã xác nhận | FR-7.3, FR-7.7 đến FR-7.11, FR-7.14 |
| CT-08 | Chờ duyệt → Bị từ chối | Người duyệt | Không thuộc đội sở hữu từ lúc tải gói. Có lý do. | Quyết định, lý do, báo cáo đã xem | FR-7.3, FR-7.7 |
| CT-09 | Chờ duyệt → Đang kiểm tra | Người duyệt | Không thuộc đội sở hữu từ lúc tải gói. Không có "bí mật thật". Có lý do. | Lý do. Báo cáo cũ vẫn giữ | FR-7.13 |
| CT-10 | Đã duyệt → Đang phát hành | Quản trị viên | Có quyết định phê duyệt. Chọn ít nhất một nhóm. Ký gói thành công. Có báo cáo quét tĩnh đầy đủ. | Nhóm, chữ ký | FR-3.5, FR-3.24, FR-3.28 |
| CT-11 | Đang phát hành → Đã duyệt (bị thay thế) | Hệ thống, trong cùng thao tác CT-10 | Bản khác của cùng mini-app được phát hành. | Phiên bản thay thế | FR-3.20 |
| CT-12 | Đang phát hành → Đã duyệt (gỡ) | Quản trị viên | Có lý do. | Lý do | FR-3.9 |
| CT-13 | Đang phát hành → Đã thu hồi | Quản trị viên | Có lý do. | Lý do | FR-3.6 |
| CT-14 | Đã duyệt → Đã thu hồi | Quản trị viên | Có lý do. | Lý do | FR-3.6, FR-3.10 |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

- Aggregate `MiniApp`: mã, tên, mô tả, biểu tượng, đội sở hữu. Giữ luật "một bản đang phát hành" và "một bản chờ", vì hai luật này nhìn qua nhiều phiên bản.
- Aggregate `MiniAppVersion`: số phiên bản, mã băm, quyền, domain, trạng thái, lịch sử trạng thái.
- Aggregate `DevTeam`: tên, các lần vào và ra của thành viên.
- Value object: `MiniAppCode` (FR-3.2), `VersionNumber` (FR-3.19), `PackageHash`, `PermissionRequest` (quyền và lý do), `Domain`.

## Luật bất biến

- Nội dung phiên bản không đổi sau khi tải lên. Mọi chuyển trạng thái nằm trong bảng CT ở trên.
- Một bản đang phát hành: FR-3.20. Một bản chờ: FR-3.12.
- Giữ cả thời điểm thành viên rời đội: FR-3.16, dùng cho FR-7.7.
- Không ai tự thêm hoặc bớt mình khỏi đội: FR-3.25.
- Hai người thao tác cùng lúc thì người tới sau bị từ chối: FR-3.17.

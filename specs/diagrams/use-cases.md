# Sơ đồ use case

```mermaid
flowchart LR
  user["Người dùng"]
  subgraph host["App chủ"]
    uc01(["UC-01 Đăng nhập"])
    uc02(["UC-02 Mở và dùng mini-app"])
    uc03(["UC-03 Cho phép dùng tính năng"])
    uc12(["UC-12 Xem và tắt quyền đã cho"])
  end
  user --- uc01
  user --- uc02
  user --- uc03
  user --- uc12
```

```mermaid
flowchart LR
  employee["Nhân viên"]
  manager["Quản lý"]
  senior["Quản lý cấp trên"]
  accountant["Kế toán"]
  subgraph child["App con"]
    uc16(["UC-16 Gửi đơn hoàn ứng"])
    uc19(["UC-19 Gửi đơn nghỉ phép"])
    uc17(["UC-17 Duyệt đơn"])
    uc18(["UC-18 Xác nhận đã chi"])
  end
  employee --- uc16
  employee --- uc19
  manager --- uc17
  senior --- uc17
  accountant --- uc18
```

```mermaid
flowchart LR
  dev["Đội phát triển"]
  admin["Quản trị viên"]
  subgraph cms["CMS và kiểm duyệt"]
    uc04(["UC-04 Nộp gói"])
    uc09(["UC-09 Xem thống kê và lỗi"])
    uc05(["UC-05 Kiểm tra gói"])
    uc08(["UC-08 Thu hồi, gỡ, quay lại bản cũ"])
    uc07(["UC-07 Phát hành"])
    uc06(["UC-06 Duyệt gói"])
    uc11(["UC-11 Quản lý nhóm, phòng, đội"])
    uc14(["UC-14 Xem nhật ký"])
    uc10(["UC-10 Đo độ chính xác của AI"])
  end
  system["Hệ thống kiểm duyệt"]
  reviewer["Người duyệt"]
  team["Nhóm dự án"]
  dev --- uc04
  dev --- uc09
  admin --- uc09
  admin --- uc08
  admin --- uc07
  admin --- uc11
  admin --- uc14
  uc05 --- system
  uc06 --- reviewer
  uc10 --- team
```

Hình 2. Sơ đồ use case. Mã UC-13 và UC-15 đã gộp vào UC-01 và UC-12.

Vẽ lại từ SRS v0.3, tách ba khung thành ba hình cho dễ đọc. Hình chỉ nối actor chính. Actor của các nhánh phụ nằm ở dòng "Actor" trong từng file UC.

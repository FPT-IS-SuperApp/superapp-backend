# Luồng chính

Mỗi hình vẽ lại luồng của một UC ở mức các phần của hệ thống. Bước nghiệp vụ lấy từ UC, tên các phần lấy từ kiến trúc v0.2. Cách chia lời gọi giữa API, worker và database là **đề xuất, chưa duyệt**. Tên endpoint nằm ở `openapi.yaml`, không ghi ở đây.

## Đăng nhập

```mermaid
sequenceDiagram
  autonumber
  actor user as Người dùng
  participant app as App chủ
  participant kc as Keycloak
  participant api as API
  user->>app: Bấm đăng nhập
  app->>kc: Mở trang đăng nhập
  user->>kc: Nhập tài khoản và mật khẩu
  alt Sai tài khoản hoặc mật khẩu
    kc-->>user: Báo lỗi, app không nhận được phiên
  else Đúng
    kc-->>app: Phiên đăng nhập
    opt Khác tài khoản trước đó trên máy
      app->>app: Xoá dữ liệu web của mọi mini-app
    end
    app->>api: Lấy danh sách mini-app
    opt Lần đầu đăng nhập
      api->>api: Tạo hồ sơ, vai trò người dùng, chưa có nhóm
    end
    api-->>app: Mini-app đang phát hành cho nhóm của người này
  end
```

UC-01. App chủ không nhìn thấy mật khẩu. Xoá dữ liệu web: FR-1.17.

## Nộp gói và kiểm tra gói

```mermaid
sequenceDiagram
  autonumber
  actor dev as Đội phát triển
  participant cms as CMS
  participant api as API
  participant store as Kho gói
  participant db as PostgreSQL
  participant worker as Worker
  participant scanner as Scanner
  participant llm as LLM
  dev->>cms: Chọn gói, nhập số phiên bản
  cms->>api: Tải gói lên
  api->>api: Kiểm đội, dung lượng, số phiên bản, bản chờ
  alt Không đạt
    api-->>cms: Từ chối, ghi rõ lý do
  else Đạt
    api->>store: Lưu gói
    api->>db: Tạo phiên bản "Đang kiểm tra" và một việc
    api-->>cms: Đã nhận gói
  end
  worker->>db: Lấy việc
  worker->>store: Đọc gói
  worker->>scanner: Đưa gói qua thư mục chung
  scanner-->>worker: Cấu trúc, manifest, kết quả quét tĩnh
  alt Gói sai
    worker->>db: Chuyển sang "Không hợp lệ", ghi từng lỗi
  else Hệ thống hỏng 3 lần
    worker->>db: Chuyển sang "Kiểm tra lỗi", ghi bước hỏng
  else Quét xong
    worker->>llm: Mã đã che bí mật và kết quả quét
    llm-->>worker: Các phát hiện, hoặc lỗi
    worker->>worker: Kiểm vị trí từng phát hiện
    worker->>db: Ghi báo cáo, chuyển sang "Chờ duyệt"
  end
```

UC-04 và UC-05, chuyển trạng thái CT-01 đến CT-04. Scanner không có mạng và không giữ bí mật (QD-61). AI hỏng thì vẫn sang "Chờ duyệt", báo cáo ghi "chưa kiểm được".

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nên hình chỉ ghi "Kho gói".]

## Duyệt và phát hành

```mermaid
sequenceDiagram
  autonumber
  actor reviewer as Người duyệt
  actor admin as Quản trị viên
  participant cms as CMS
  participant api as API
  participant db as PostgreSQL
  reviewer->>cms: Mở phiên bản "Chờ duyệt"
  cms->>api: Lấy báo cáo, mã, phần thay đổi
  api-->>cms: Dữ liệu đã gom sẵn
  reviewer->>cms: Xử lý từng phát hiện, bấm phê duyệt
  cms->>api: Gửi quyết định
  api->>api: Kiểm đội, phát hiện mức Cao, file chưa kiểm được
  alt Không đủ điều kiện
    api-->>cms: Từ chối, liệt kê phần còn thiếu
  else Đủ
    api->>db: Lưu quyết định, chuyển sang "Đã duyệt"
    api-->>cms: Đã duyệt
  end
  admin->>cms: Chọn nhóm, bấm phát hành
  cms->>api: Phát hành
  api->>api: Kiểm lại quyết định và báo cáo quét tĩnh, ký gói
  alt Ký lỗi
    api-->>cms: Báo lỗi, mọi trạng thái giữ nguyên
  else Ký được
    api->>db: Một giao dịch: bản cũ về "Đã duyệt", bản mới "Đang phát hành"
    api-->>cms: Đã phát hành
  end
```

UC-06 và UC-07, chuyển trạng thái CT-07, CT-10, CT-11. Người thuộc đội sở hữu từ lúc nộp gói không duyệt được (FR-7.7). Ký lỗi: FR-3.24.

## Mở mini-app

```mermaid
sequenceDiagram
  autonumber
  actor user as Người dùng
  participant app as App chủ
  participant web as WebView
  participant api as API
  participant store as Kho gói
  user->>app: Chọn mini-app
  app->>api: Hỏi phiên bản đang phát hành cho người này
  api-->>app: Số phiên bản, mã băm, chữ ký, quyền, domain
  opt Máy chưa có gói của phiên bản đó
    app->>api: Tải gói
    api->>store: Đọc gói
    store-->>api: Gói
    api-->>app: Gói
  end
  app->>app: Kiểm mã băm và chữ ký
  alt Sai
    app-->>user: Xoá gói, báo gói không hợp lệ
  else Đúng
    app->>web: Chạy gói trong vùng dữ liệu riêng
    app->>app: Ghi một lượt mở
  end
```

UC-02, bước 1 đến 6. App tải gói qua API, không tải thẳng từ kho (ADR-9). Không có mạng lúc mở thì không chạy, kể cả khi đã có gói (FR-1.13).

## Hỏi trạng thái và thu hồi

```mermaid
sequenceDiagram
  autonumber
  actor admin as Quản trị viên
  participant api as API
  participant app as App chủ
  participant web as WebView
  loop Mỗi 60 giây khi mini-app ở nền trước
    app->>api: Hỏi trạng thái phiên bản đang chạy
    api-->>app: Chạy tiếp
  end
  admin->>api: Thu hồi, ghi lý do (qua CMS)
  api->>api: Chuyển sang "Đã thu hồi"
  app->>api: Lần hỏi kế tiếp
  alt Bị thu hồi
    api-->>app: Đã thu hồi
    app->>web: Đóng mini-app, xoá gói
  else Hết phiên, bị khoá, hoặc không còn trong nhóm
    api-->>app: Không còn quyền
    app->>web: Đóng mini-app
  else Bị thay thế hoặc gỡ phát hành
    api-->>app: Cho dùng nốt
  else Không hỏi được quá 5 phút từ lần thành công cuối
    app->>web: Đóng mini-app, báo mất kết nối
  end
```

UC-02 bước 7 và UC-08. Thứ tự xét các nhánh theo QD-45 (đề xuất). Nhịp 60 giây và hạn 5 phút: FR-1.9, FR-1.11.

## Mini-app xin dùng tính năng

```mermaid
sequenceDiagram
  autonumber
  actor user as Người dùng
  participant mini as Mini-app
  participant app as App chủ
  participant api as API
  participant os as Android
  mini->>app: Gọi tính năng qua SDK
  app->>app: Lấy mã mini-app từ origin, kiểm quyền đã khai
  alt Quyền chưa khai
    app-->>mini: Mã lỗi "chưa khai quyền"
  else Đã khai, chưa có lựa chọn
    app->>user: Hộp hỏi: tên, đội, lý do, chỗ tắt sau này
    alt Đồng ý
      user->>app: Đồng ý
      app->>api: Lưu lựa chọn
      alt Không lưu được
        app-->>mini: Mã lỗi "chưa lưu được lựa chọn"
      else Lưu được
        app->>os: Xin quyền hệ điều hành nếu cần
        os-->>app: Kết quả
        app-->>mini: Dữ liệu, hoặc mã lỗi riêng
      end
    else Từ chối
      user->>app: Từ chối
      app->>api: Lưu lựa chọn
      app-->>mini: Mã lỗi "bị từ chối quyền"
    end
  end
```

UC-03. Đã đồng ý và lý do không đổi thì bỏ qua hộp hỏi. Mẫu thông điệp và mã lỗi của bridge có bản gốc ở `superapp-web`.

## Gửi và duyệt đơn hoàn ứng

```mermaid
sequenceDiagram
  autonumber
  actor emp as Nhân viên
  actor mgr as Quản lý
  participant mini as Mini-app
  participant app as App chủ
  participant req as Máy chủ lưu đơn
  participant api as API
  emp->>mini: Nhập đơn, bấm gửi
  mini->>app: Xin token danh tính
  app->>api: Xin token cho đúng mini-app này
  api-->>app: Token hạn 5 phút
  app-->>mini: Token
  mini->>req: Gửi đơn kèm mã gửi
  req->>req: Kiểm token bằng khoá công khai, kiểm mã gửi
  req->>api: Hỏi phòng và quản lý
  alt Không hỏi được nền tảng
    req-->>mini: Từ chối, báo thử lại
  else Hỏi được
    req->>req: Lưu đơn, "chờ quản lý"
    req-->>mini: Đã nhận
  end
  mgr->>mini: Duyệt đơn
  mini->>req: Gửi quyết định kèm token của quản lý
  req->>api: Hỏi lại phòng và quản lý
  api-->>req: Người này còn là quản lý của phòng
  req->>req: Chuyển sang "chờ kế toán"
```

UC-16 và UC-17. Mini-app không bao giờ cầm token của app chủ (QD-62). Máy chủ lưu đơn hỏi lại ở mỗi lần xử lý (QD-78). Gửi lại cùng mã gửi không tạo đơn thứ hai (FR-9.8).

Hình chưa vẽ thông báo và ảnh hoá đơn:

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy.]

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn.]

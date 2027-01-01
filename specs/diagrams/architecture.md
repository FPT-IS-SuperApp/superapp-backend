# Sơ đồ kiến trúc

## Một mini-app đi từ đội phát triển đến người dùng

```mermaid
flowchart TD
  dev["Đội phát triển"] -->|"gói .zip"| cms["CMS: đăng ký, tải gói,<br>quản lý phiên bản"]
  cms --> pipe["Pipeline: giải nén,<br>phân tích tĩnh"]
  pipe --> ai(["AI Agent đọc mã,<br>báo cáo rủi ro"])
  ai --> ok{"Người duyệt<br>đồng ý?"}
  ok -->|"không: ghi lý do,<br>sửa rồi gửi lại"| dev
  ok -->|"có"| rel["Phát hành theo nhóm<br>người dùng, thu hồi"]
  rel --> app["App chủ: đăng nhập một lần,<br>tải và chạy mini-app"]
  app --> user["Người dùng"]
  user --> stat["Thống kê lượt dùng<br>và lỗi trên CMS"]
  classDef ours fill:#e6f5e9,stroke:#222,color:#111
  class cms,pipe,ai,ok,rel,app,stat ours
```

Hình 1. Đường đi của một mini-app. Ô xanh là phần nhóm xây.

Vẽ lại từ SRS v0.3 mục 2.1.

## Các phần của hệ thống

```mermaid
flowchart TD
  app["App chủ (Flutter)"] -->|"đăng nhập"| kc["Đăng nhập (Keycloak)"]
  app --> api["API (FastAPI): catalog, release, review, usage"]
  cms["CMS (React)"] --> api
  api --> db[("PostgreSQL: dữ liệu chính<br>và hàng đợi việc cần kiểm")]
  api -->|"lưu, lấy gói"| store["Kho gói, chưa chốt"]
  worker["Worker (Python)"] -->|"lấy việc, ghi báo cáo"| db
  worker -->|"đọc gói"| store
  worker --> llm["LLM bên ngoài hoặc nội bộ"]
  worker <-->|"thư mục chung, không qua mạng"| scanner["Scanner: giải nén, quét tĩnh,<br>không có mạng, không giữ mật khẩu nào"]
  classDef ours fill:#e6f5e9,stroke:#222,color:#111
  classDef open fill:#fff3c4,stroke:#222,color:#111
  class app,kc,api,cms,db,worker,scanner ours
  class store open
```

Mũi tên nghĩa là "gọi tới". Ô xanh là phần nhóm viết hoặc tự dựng, ô vàng là phần chưa chốt. Không phần nào chạy mã trong gói. CMS cũng đăng nhập qua Keycloak.

Hình này theo kiến trúc v0.2 mục 2, chưa có máy chủ lưu đơn (QD-78). Repo này hiện mới có API, worker và PostgreSQL.

> [MÂU THUẪN: MT-9. Kiến trúc v0.2 mục 9.2 đề xuất SeaweedFS. QD-63 và QD-69 đã bỏ SeaweedFS. Hình trên chỉ ghi "chưa chốt".]

## Chiều gọi giữa các module backend

```mermaid
flowchart TD
  usage["usage<br>lượt mở và lỗi"] --> catalog["catalog<br>mini-app, đội, phiên bản, 9 trạng thái"]
  release["release<br>phát hành, ký gói, đồng ý quyền"] --> catalog
  release --> review["review<br>báo cáo, quyết định duyệt"]
  review --> catalog
```

Mọi mũi tên đi qua `public.py` của module được gọi. `catalog` không gọi module nào. Phần `shared` (đăng nhập, kết nối database, hàng đợi, nhật ký thao tác) module nào cũng dùng được, và không gọi module nào. Theo kiến trúc v0.2 mục 3.1.

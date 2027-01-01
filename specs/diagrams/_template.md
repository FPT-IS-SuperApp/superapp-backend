# Mẫu sơ đồ

Chép khối cần dùng, xoá phần còn lại. Luật vẽ ở [README.md](README.md).

## Use case

```mermaid
flowchart LR
  actor["Vai trò"]
  subgraph system["Phần hệ thống"]
    uc00(["UC-00 Động từ và danh từ"])
  end
  actor --- uc00
```

## Các phần và chiều gọi

Mức 1 chỉ có hệ thống, người dùng và hệ thống ngoài. Mức 2 mở hệ thống thành app, API, database. Không trộn hai mức trong một hình.

```mermaid
flowchart TD
  user["Người dùng"] --> app["App chủ"]
  subgraph own["Phần nhóm xây"]
    app -->|"HTTPS"| api["API"]
    api --> db[("PostgreSQL")]
  end
  api --> outside["Hệ thống ngoài"]
  classDef ours fill:#e6f5e9,stroke:#222,color:#111
  classDef open fill:#fff3c4,stroke:#222,color:#111
  class app,api,db ours
  class outside open
```

Ô xanh là phần nhóm xây, ô vàng là phần chưa chốt.

## Sequence

```mermaid
sequenceDiagram
  autonumber
  actor user as Người dùng
  participant app as App chủ
  participant api as API
  user->>app: làm gì
  app->>api: gọi gì
  alt được phép
    api-->>app: trả gì
  else không được phép
    api-->>app: 403, báo gì
  end
```

Nét liền là lời gọi, nét đứt là trả lời. Vẽ ít nhất một nhánh lỗi.

## State

```mermaid
stateDiagram-v2
  state "Chờ xử lý" as pending
  state "Đã xong" as done
  [*] --> pending: CT-00 tạo
  pending --> done: CT-00 xử lý
  done --> [*]
```

Mỗi mũi tên một mã CT. Điều kiện viết ở bảng CT, không nhét vào hình.

## ER

```mermaid
erDiagram
  PARENT ||--o{ CHILD : "có"
  PARENT {
    string code UK "duy nhất"
  }
  CHILD {
    datetime created_at
  }
```

`||` là đúng một, `o{` là không hoặc nhiều, `|{` là một hoặc nhiều.

# Tasks

Các giả định trong `proposal.md` đã chốt ngày 02/01/2027 (QD-107), được bắt đầu làm.

## 1. Hợp đồng và dữ liệu

- [ ] 1.1 Viết mọi endpoint, kiểu dữ liệu và mã lỗi trong `design.md` vào `openapi/openapi.yaml`; kiểm bằng một trình kiểm OpenAPI 3.1. Gộp cùng nhánh với code route, vì `tests/test_contract.py` đòi hai bên khớp nhau
- [ ] 1.2 Viết `schemas/manifest.schema.json`; test nhận manifest mẫu và bắt được từng trường sai
- [ ] 1.3 Thêm bảng vào `app/models.py` và một migration mới; `alembic upgrade head` rồi `downgrade` chạy được trên database trống
- [ ] 1.4 Thêm `DEMO_MODE`, `PACKAGE_DIR` vào `app/config.py`, `.env.example`, `compose.yaml`, `.railway/railway.ts`; test giá trị mặc định là tắt

## 2. Đăng nhập tạm và dữ liệu mẫu

- [ ] 2.1 Viết lệnh `python -m app.demo seed` và `reset`; test chạy `seed` hai lần không sinh trùng và cả hai lệnh bị từ chối khi tắt demo
- [ ] 2.2 Viết đăng nhập, đăng xuất, `GET /me` và dependency kiểm vai trò; test đủ kịch bản của spec `auth`
- [ ] 2.3 Đổi mọi lỗi, kể cả lỗi 422 mặc định, về mẫu `Error`; test một lỗi mỗi loại

## 3. Mini-app và gói

- [ ] 3.1 Viết `PackageStore` và bản lưu thư mục; test ghi, đọc và trường hợp thư mục không ghi được
- [ ] 3.2 Viết đăng ký, tải gói, danh sách và chi tiết phiên bản; test đủ kịch bản của spec `catalog`
- [ ] 3.3 Viết handler `check_package` cho worker; test đủ kịch bản của spec `package-check`, gồm năm gói sai của AC-05.1

## 4. Duyệt, phát hành, thu hồi

- [ ] 4.1 Viết danh sách chờ duyệt và quyết định; test đủ kịch bản của spec `review`, gồm hai quyết định cùng lúc
- [ ] 4.2 Viết phát hành và thu hồi; test đủ kịch bản của spec `release` phía CMS
- [ ] 4.3 Viết bốn API cho app và lưu lựa chọn quyền; test đủ kịch bản còn lại của `release` và `consent`

## 5. Kiểm tra chung

- [ ] 5.1 `docker compose up --build` từ máy sạch có API, worker và dữ liệu mẫu; cập nhật `README.md` với đúng các lệnh đã chạy
- [ ] 5.2 Một test đi hết luồng qua API: đăng ký, tải gói, kiểm, duyệt, phát hành, mở, tải gói, thu hồi, mở lại bị từ chối
- [ ] 5.3 `ruff format --check`, `ruff check` và `pytest` đều đạt

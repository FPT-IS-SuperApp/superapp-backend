# superapp-backend

FastAPI API và worker dùng chung một bộ mã Python 3.14; Postgres; deploy bằng Railway.

## Luật bắt buộc
- Sửa `openapi/openapi.yaml` TRƯỚC khi thêm hoặc đổi route, rồi mới code cho khớp. Mỗi route phải có `operation_id` trùng `operationId` trong spec.
- Không đọc, in hoặc commit `.env`. Thêm biến môi trường thì cập nhật `app/config.py`, `.env.example`, `compose.yaml` và `.railway/railway.ts`.
- Đổi `app/models.py` thì phải kèm migration mới. Không sửa migration đã merge vào `main`.
- Không tự chạy `railway config apply`: resource thiếu trong `railway.ts` sẽ bị xoá trên Railway. Chỉ chạy `railway config plan` rồi đưa kết quả cho người dùng.
- Không tạo `railway.json` hoặc `railway.toml`: Railway ngừng đọc chúng từ 2027-01-01.

## Quy ước
- Thêm thư viện bằng `uv add`, không dùng `pip install`. Chạy lệnh Python qua `uv run`.
- Dùng SQLAlchemy sync; route có truy cập database viết bằng `def`, không dùng `async def`.
- API giao việc cho worker bằng cách thêm dòng vào bảng `jobs`; handler đăng ký trong `app/worker/handlers.py` và không gọi `session.commit()`.
- Code dùng chung cho API và worker đặt trực tiếp trong `app/`, không import chéo giữa `app/api` và `app/worker`.

## Kiểm tra trước khi báo xong
```powershell
uv run ruff format --check .
uv run ruff check .
uv run pytest
```
Test cần Postgres ở `localhost:5433` (`docker compose up -d db`), hoặc đặt `TEST_DATABASE_URL` trỏ tới database có tên kết thúc bằng `_test`. Database đó bị xoá và tạo lại mỗi lần chạy.

## Đọc thêm khi cần
- Khi chạy local hoặc deploy: đọc `README.md`.

# superapp-backend
API FastAPI, worker kiểm duyệt gói, database và Docker Compose của Super App

## Đọc trước
- `AGENTS.md`: luật của repo, cho người và cho agent.
- `specs/`: bản gốc nghiệp vụ của cả ba repo. Bắt đầu từ `specs/README.md`.
- `docs/onboarding.md`: cài máy từ đầu. `docs/workflow.md`: từ story tới khi gộp. `docs/shipping.md`: đưa bản mới lên và quay lại bản cũ.

## Cấu trúc
- `openapi/openapi.yaml`: hợp đồng API, **sửa file này trước khi code**. `tests/test_contract.py` báo lỗi nếu route lệch spec.
- `app/api/`: FastAPI. `app/worker/`: worker. Cả hai dùng chung `app/models.py`, `app/db.py`, `app/config.py`.
- `migrations/`: Alembic.
- `.railway/railway.ts`: hạ tầng Railway.

API giao việc bằng cách thêm một dòng vào bảng `jobs`; worker xử lý bằng hàm đăng ký trong `app/worker/handlers.py`.

## Chạy local
```powershell
docker compose up --build
```
API: http://localhost:8000/docs. Postgres: `localhost:5433`.

## Phát triển
Cần [uv](https://docs.astral.sh/uv/). Chạy ngoài Docker thì tạo file `.env` và đặt `DATABASE_URL` (database của `docker compose` là `postgresql://postgres:postgres@localhost:5433/superapp`).
```powershell
uv sync
docker compose up -d db
uv run ruff check .
uv run pytest
uv run alembic revision --autogenerate -m "mo ta thay doi"
```

## Đăng nhập
API đăng nhập qua Keycloak, và Keycloak nối tới Google. Trong Google Cloud Console, tạo OAuth client loại "Web application" với Authorized redirect URI:
```
http://localhost:8080/realms/superapp/broker/google/endpoint
```
Đặt `GOOGLE_CLIENT_ID` và `GOOGLE_CLIENT_SECRET` trong `.env`, chạy `docker compose up --build`, rồi mở http://localhost:8000/auth/login. Phải dùng `localhost`, không dùng `127.0.0.1`.
- Trang quản trị Keycloak: http://localhost:8080, tài khoản `admin`, mật khẩu `admin`, chỉ dùng trên máy local.
- Keycloak chỉ đọc `keycloak/superapp-realm.json` và hai biến Google ở lần chạy đầu. Đổi sau đó thì sửa trong trang quản trị, mục Identity providers.
- Chạy API ngoài Docker thì đặt thêm `KEYCLOAK_ISSUER`, `KEYCLOAK_CLIENT_SECRET`, `KEYCLOAK_REDIRECT_URI` trong `.env`, giá trị như ở `compose.yaml`.
- Trên Railway, đặt các biến `KEYCLOAK_*` cho service `api` trong dashboard trước khi apply. Chưa có Keycloak trên Railway.

## Tài liệu API
Mở [docs/api.html](docs/api.html) bằng trình duyệt. Sửa `openapi/openapi.yaml` xong thì sinh lại:
```powershell
uv run python scripts/gen_api_docs.py
```

## Deploy Railway
Cần Node và [Railway CLI](https://docs.railway.com/cli) bản mới. Code phải có trên nhánh `main` ở GitHub.
```powershell
npm ci
railway login
railway init
railway config plan
railway config apply
```
- `railway init` tạo project mới; nếu đã có project thì dùng `railway link`.
- Đọc kỹ plan trước khi apply: resource có trên Railway mà thiếu trong `railway.ts` sẽ bị xoá.
- Tạo domain công khai cho service `api` trong dashboard (Settings > Networking).
- Push git không áp dụng `railway.ts`; sửa file này thì phải apply lại.
- Migration chạy tự động trước mỗi lần deploy `api`.

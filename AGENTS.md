# superapp-backend

FastAPI API và worker kiểm duyệt gói của Super App, dùng chung một bộ mã Python 3.14, dữ liệu nằm ở PostgreSQL, triển khai bằng Railway (còn chờ CH-05, xem `docs/shipping.md`).
Repo này cũng giữ bản gốc nghiệp vụ của cả ba repo ở `specs/`, và bản gốc hợp đồng API ở `openapi/openapi.yaml`.

## Đọc gì khi nào

- Trước khi viết proposal hoặc đổi hành vi: đọc UC liên quan trong `specs/use-cases/`, R trong `specs/business-requirements/`, và luật trong `specs/entities/<context>.md`.
- Chưa biết story thuộc UC nào: tìm mã story trong frontmatter, `rg "S21\b" specs/use-cases`. Trường `repos` của UC không có repo này thì dừng và báo người giao.
- Gặp mã QD, CH, RR, hoặc định chọn khác với cách đang làm: tìm trong `docs/decisions.md` và `docs/adr/README.md`.
- Gặp `[MÂU THUẪN: MT-n]`: hỏi người dùng, không tự chọn một bên. Bảng gom ở cuối `docs/decisions.md`.
- Đặt tên trong code hoặc trên màn hình: theo `specs/glossary.md`.
- Mở nhánh, mở PR, hoặc không chắc ai duyệt: đọc `docs/workflow.md`.
- Đưa bản mới lên, hoặc quay lại bản cũ: đọc `docs/shipping.md`.
- Thêm hoặc đổi API: đọc `specs/actors-and-permissions.md` để biết vai trò nào được gọi.
- Đọc hoặc kiểm gói mini-app: đọc `specs/mini-app-package.md` và `specs/finding-codes.md`.
- Viết file mới trong `specs/` hoặc `docs/`: lấy mẫu theo bảng ở `docs/README.md`.
- Vẽ hoặc sửa sơ đồ: đọc `specs/diagrams/README.md`. Chỉ dùng Mermaid trong `.md`.
- Viết báo cáo review, pentest, hiệu năng, đối chiếu spec: file HTML trong `docs/audit-report/`, đọc `README.md` ở đó.
- Chạy local hoặc deploy: đọc `README.md`. Cài máy từ đầu: đọc `docs/onboarding.md`.

## Kiến trúc và chỗ đặt code

Bốn module `catalog`, `review`, `release`, `usage`, và phần dùng chung `shared`. **Chưa module nào có thật**: code hiện nằm ở `app/api/`, `app/worker/` và các file trong `app/`. Module mới đặt ở `app/<module>/`, theo bảng này:

| Hexagonal | Trong repo | Luật |
|---|---|---|
| Lõi nghiệp vụ | `app/<module>/domain/` | Chỉ Python thuần |
| Use case | `app/<module>/application/` | Mỗi việc một hàm |
| Port ra | `Protocol` khai trong `application/` | Chỉ tạo cho thứ ngoài module: database, kho gói, LLM, scanner, khoá ký, module khác |
| Adapter ra | `app/<module>/infrastructure/` | Không chứa luật nghiệp vụ |
| Adapter vào | `app/<module>/api/`, handler của worker | Kiểm đầu vào, gọi application, đổi lỗi thành mã HTTP |
| Cửa vào giữa các module | `app/<module>/public.py` | Đường duy nhất để module khác gọi vào |
| Nơi ghép | `app/<module>/wiring.py` | Nối port với adapter |

- `usage` không có `domain/`.
- Module chỉ gọi module khác qua `public.py`, và không đọc bảng của module khác.
- Chiều gọi không có vòng: `usage`, `release`, `review` gọi `catalog`; `release` gọi `review`. `catalog` và `shared` không gọi module nào. `catalog` cần báo có gói mới thì thêm việc vào hàng đợi.
- Trạng thái phiên bản chỉ đổi trong `catalog`, theo bảng CT-01 đến CT-14 ở `specs/entities/catalog.md`.
- Không chạy mã trong gói mini-app ở bất kỳ bước nào.
- Change tạo module đầu tiên phải thêm `import-linter` vào CI để kiểm các luật trên.

Ví dụ, luật "không duyệt gói của đội mình" (FR-7.7): hàm kiểm nằm trong `app/review/domain/`, hàm duyệt trong `app/review/application/` gọi nó, lịch sử vào và ra đội lấy qua một port nối tới `app/catalog/public.py`. Route chỉ đổi lỗi thành 403.

Luật cho code đang có:

- Sửa `openapi/openapi.yaml` **trước** khi thêm hoặc đổi route, rồi viết code cho khớp. Mỗi route có `operation_id` trùng `operationId`. Ở spec PR thì hợp đồng chỉ ghi trong `design.md`, `openapi.yaml` đổi đầu tiên trong code PR.
- Sửa `openapi/openapi.yaml` xong thì chạy `uv run python scripts/gen_api_docs.py` để sinh lại `docs/api.html`. Không sửa tay file HTML đó. `tests/test_contract.py` báo lỗi khi hai file lệch nhau.
- SQLAlchemy chạy sync. Route truy cập database viết bằng `def`, không dùng `async def`.
- API giao việc cho worker bằng cách thêm dòng vào bảng `jobs`. Handler đăng ký ở `app/worker/handlers.py` và không gọi `session.commit()`.
- Code dùng chung đặt trực tiếp trong `app/`. Không import chéo giữa `app/api` và `app/worker`.
- Đổi `app/models.py` thì kèm migration mới. Migration phải chạy được với code của bản trước, vì quay lại bản cũ không chạy migration lùi.
- Thêm thư viện bằng `uv add`, không dùng `pip install`. Chạy Python qua `uv run`.

## Đường đi của một thay đổi

| Loại việc | Spec PR và change | Tiêu đề code PR |
|---|---|---|
| Hành vi mới hoặc đổi | Có. Nhánh `spec/UC-xx-<tên>`, rồi `feat/UC-xx-<tên>` từ `main` sau khi spec PR đã gộp | `feat(UC-04): ...` |
| Sửa bug cho đúng spec đang có | Không. Test tái hiện bug, tên test ghi mã AC | `fix(UC-04): ...` |
| Refactor, công cụ, tài liệu, bug kỹ thuật không thuộc UC nào | Không | `refactor: ...`, `chore: ...`, `docs: ...` |
| Sửa gấp có đổi hành vi | Code trước, gắn nhãn `needs-spec`, spec PR trong 24 giờ | `fix(UC-04): ...` |

- Tạo change bằng `/openspec-propose`, làm bằng `/openspec-apply-change`, xong thì `/openspec-archive-change` (Codex: `$openspec-...`). Tên change viết thường, không dấu: `uc-04-nop-goi-zip`.
- Tiêu đề spec PR: `spec(UC-04): ...`.
- Code PR chỉ sửa `tasks.md` và `design.md` trong thư mục change. Cần đổi spec thì dừng, mở spec PR.
- Mỗi AC có ít nhất một test. AC không có test thì `tasks.md` ghi `Không test AC-04.3: <lý do>`.
- Nội dung AC chỉ viết đầy đủ ở UC. Nơi khác dẫn mã.
- Đổi một con số hoặc một luật: tìm cả con số lẫn mã FR trong `specs/`, `docs/`, `openspec/`, sửa hết trong một spec PR. Ví dụ ở `docs/workflow.md`.

## Test

- Test theo UC: `tests/use_cases/<context>/test_uc_04_nop_goi.py`, tên hàm `test_ac_04_3_<mô tả>`. Chưa có test thì không tạo thư mục hay file rỗng.
- Test kỹ thuật không thuộc UC nào giữ ở `tests/`, như `test_contract.py`, `test_worker.py`.
- Test cần PostgreSQL ở `localhost:5433` (`docker compose up -d db`), hoặc đặt `TEST_DATABASE_URL` tới một database có tên kết thúc bằng `_test`. Database đó **bị xoá và tạo lại mỗi lần chạy**.

## Kiểm tra trước khi báo xong

```powershell
uv run ruff format --check .
uv run ruff check .
uv run pytest
npx -y @fission-ai/openspec@2.5.0 validate --all --strict
node scripts/check-trace.mjs
node --test scripts/*.test.mjs
```

Code PR có change thì thêm `node scripts/check-trace.mjs --change <tên>`. Trước khi mở PR, chạy skill `review-pr`.
`scripts/check-trace.mjs`, `.github/workflows/spec-check.yml`, `.agents/roles/`, `openspec/schemas/superapp/`, `docs/audit-report/_template.html`, skill `review-pr` và `ship-sprint` có bản gốc ở repo này. Sửa xong thì chép sang web và mobile.

## graphify

Cần hiểu quan hệ giữa nhiều file thì chạy `graphify query "<câu hỏi>"` trước khi đọc từng file. Đồ thị cũ thì chạy `graphify update .`. Máy không có lệnh `graphify` thì tìm bằng cách thường.

## Ranh giới

- Không đọc, in hay commit `.env`. Thêm biến môi trường thì cập nhật đủ ba nơi: `app/config.py`, `compose.yaml`, `.railway/railway.ts`.
- Không sửa migration đã gộp vào `main`. Cần đổi thì viết migration mới.
- Không tự chạy `railway config apply`: resource thiếu trong `railway.ts` sẽ bị xoá trên Railway. Chỉ chạy `railway config plan` rồi đưa kết quả cho người dùng.
- Không tạo `railway.json` hoặc `railway.toml`: Railway ngừng đọc hai file này từ 2027-01-01.
- Hỏi trước khi push, gộp PR, gắn tag hoặc triển khai.
- Không ghi bí mật, số điện thoại hay email thật vào code, test, tài liệu.

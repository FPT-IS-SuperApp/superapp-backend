# Cài máy từ đầu

Dành cho người mới, dùng Windows và PowerShell. Làm lần lượt, mỗi bước có câu "Xong khi". Làm xong hết thì đọc [workflow.md](workflow.md).

Lệnh báo `running scripts is disabled on this system` thì thêm `.cmd` vào tên lệnh: `npm.cmd`, `npx.cmd`, `openspec.cmd`.

## 1. Công cụ nền

```powershell
winget install Git.Git GitHub.cli OpenJS.NodeJS.LTS astral-sh.uv BurntSushi.ripgrep.MSVC Docker.DockerDesktop
```

Đóng rồi mở lại PowerShell, khởi động Docker Desktop, rồi kiểm:

```powershell
git --version; gh --version; node --version; uv --version; rg --version; docker version
```

Xong khi: cả sáu lệnh in ra số phiên bản, và Node từ 22.20 trở lên. Python không cần cài riêng, uv tự tải Python 3.14 ở bước 3.

## 2. Lấy code

Bốn repo phải nằm cạnh nhau trong cùng một thư mục, vì các repo kia đọc `../superapp-backend/specs/`.

```powershell
git config --global user.name "Tên của bạn"
git config --global user.email "email dùng trên GitHub"
gh auth login
mkdir superapp; cd superapp
gh repo clone FPT-IS-SuperApp/superapp-backend
gh repo clone FPT-IS-SuperApp/superapp-web
gh repo clone FPT-IS-SuperApp/superapp-mobile
gh repo clone FPT-IS-SuperApp/superapp-miniapps
```

Xong khi: `ls superapp-backend/specs` thấy `README.md`. Clone được nhưng không push được thì xin quản trị viên của org `FPT-IS-SuperApp` cấp quyền ghi.

## 3. Chạy backend

```powershell
cd superapp-backend
uv sync
docker compose up -d --wait db
uv run pytest
```

Xong khi: pytest báo `passed`. Test dùng database `superapp_test` ở cổng 5433, database này bị xoá và tạo lại mỗi lần chạy.

Muốn chạy API: `docker compose up --build`, rồi mở http://localhost:8000/docs.

## 4. OpenSpec

Vẫn đứng ở `superapp-backend`:

```powershell
npm install -g @fission-ai/openspec@2.5.0
npm install -g pnpm@12.23.0
openspec config set telemetry.enabled false
openspec store register . --id superapp-backend --yes
openspec validate --all --strict
```

Xong khi: `openspec store list` có dòng `superapp-backend`, và lệnh cuối không báo lỗi. Bước `store register` giúp web và mobile tìm thấy spec của backend. Chuyển thư mục repo đi chỗ khác thì chạy lại.

## 5. graphify

Vẽ đồ thị quan hệ giữa các file để agent hỏi nhanh. Chọn `claude` hoặc `codex` theo agent bạn dùng, dùng cả hai thì chạy cả hai dòng.

```powershell
uv tool install graphifyy==0.9.102
uv tool update-shell
graphify install --platform claude
graphify install --platform codex
```

Báo không tìm thấy lệnh `graphify` thì đóng rồi mở lại PowerShell, chạy tiếp từ dòng thứ ba. Rồi chạy hai lệnh này ở **từng repo**:

```powershell
graphify update .
graphify hook install
```

Xong khi: `graphify query "Job"` ở backend trả về vài node. `graphify hook install` chỉ ghi vào `.git/` và `.gitattributes`, nên `git status` vẫn sạch. Từ đó mỗi lần commit hoặc đổi nhánh, đồ thị tự cập nhật ở nền, nhật ký nằm ở `.cache/graphify-rebuild.log` trong thư mục người dùng.

Không chạy `graphify install --project`. Lệnh đó ghi thêm file vào repo và làm máy chưa có graphify báo lỗi.

## 6. Agent

Cài agent bạn dùng, rồi đăng nhập ở lần mở đầu tiên:

```powershell
npm install -g @anthropic-ai/claude-code
npm install -g @openai/codex
```

Skill và ba vai soát đã nằm sẵn trong repo, không phải cài.

**Claude Code:** mở ở thư mục của repo. Xong khi gõ `/` thấy `openspec-propose` và `review-pr`.

**Codex:** mở **từng repo một lần** và chọn tin cậy dự án. Chưa tin cậy thì Codex không nạp `.codex/`, ba vai soát không có mặt, và không có cảnh báo nào. Xong khi gõ `$` thấy `openspec-propose`, và Codex trả lời được câu "có agent tên `spec_reviewer` không?".

**impeccable** (chỉ web và mobile): skill nằm sẵn trong repo, nhưng engine của nó tải từ GitHub ở lần chạy đầu, nên lần đó cần mạng. Máy đã cài bản chung cũ hơn thì bản cũ có thể được dùng thay bản 4.13.22 của repo. Cập nhật bản chung:

```powershell
npx impeccable update --user --providers=claude --yes
npx impeccable update --user --providers=codex --yes
```

Xong khi: gõ `/` (Codex: `$`) ở repo web hoặc mobile thấy `impeccable`.

**Làm mobile:** Flutter và Android SDK cài ở change `demo-local` của `superapp-mobile`, việc 1.1. Trang này chưa có bước đó.

## 7. Kiểm lần cuối

Ở mỗi repo:

```powershell
node scripts/check-trace.mjs
node --test scripts/*.test.mjs
git status
```

Xong khi: không có lỗi, không có dòng `CHƯA KIỂM được mã`, và `git status` sạch. Cảnh báo về kịch bản chưa ghi mã AC là của change `demo-local`, không phải lỗi máy bạn.

## Hay gặp

| Hiện tượng | Nguyên nhân và cách sửa |
|---|---|
| `CHƯA KIỂM được mã, không tìm thấy specs/` | Ba repo không nằm cạnh nhau. Chuyển lại, hoặc đặt `$env:SUPERAPP_SPECS` bằng đường dẫn tới `superapp-backend/specs` |
| pytest báo không nối được cổng 5433 | Docker Desktop chưa chạy, hoặc chưa `docker compose up -d db` |
| Agent không biết luật của repo | Mở agent ở thư mục cha. Phải mở ở đúng thư mục của repo |
| `openspec` báo không tìm thấy store | Chạy lại `store register` ở bước 4 |

Không có Docker thì đặt `TEST_DATABASE_URL` trỏ tới một PostgreSQL khác. Tên database phải kết thúc bằng `_test`, và dữ liệu trong đó sẽ bị xoá.

# Cách làm việc

Một quy tắc chung: spec trước, code sau, test nối được về tiêu chí nghiệm thu. File này dùng cho cả ba repo.

## Ai làm gì

**Người giữ vai và luật ai duyệt PR nào là đề xuất, nhóm chưa chốt.** Riêng phần AI Agent do Huy, Linh và Phúc làm (QD-31), nên ở phần đó cả ba cũng giữ vai Dev.

| Vai | Người | Agent hỗ trợ | Chịu trách nhiệm |
|---|---|---|---|
| BA | Linh | `spec-reviewer` | UC, AC, từ dùng chung. Duyệt spec PR |
| SA | Huy, Phúc | `spec-reviewer` | Entity, ADR, `design.md`. Duyệt spec PR |
| Dev | Kiệt, Lạc, Huy | Agent chính và skill OpenSpec | Change, code, test |
| Người soát code | Một dev không viết PR đó | `code-reviewer` | Code khớp spec, AC có test, đúng lớp |
| Bảo mật | Linh, Phúc | `security-reviewer` | PR đụng vùng nhạy cảm |
| Đưa bản mới lên | Lạc | Skill `ship-sprint` | Tag, triển khai, quay lại bản cũ |
| Quản lý sprint | Phúc | Không có | [sprints.md](sprints.md), sheet |

Không ai duyệt PR của chính mình. Người duyệt trùng người viết thì người còn lại của vai đó duyệt. Linh viết spec PR thì Huy và Phúc cùng duyệt.

Vùng nhạy cảm gồm: giải nén và quét gói, đăng nhập và phân quyền, JS bridge, token, mã nguồn gửi cho LLM, khoá ký, bí mật. Danh sách đầy đủ ở `.agents/roles/security-reviewer.md`.

## Ba loại PR

| Loại | Nhánh | Tiêu đề | Chứa gì | Ai duyệt |
|---|---|---|---|---|
| Spec | `spec/UC-04-<tên>` | `spec(UC-04): ...` | `specs/`, `openspec/changes/<tên>/`, `docs/`. Không có code | BA và một SA |
| Code | `feat/UC-04-<tên>` hoặc `fix/UC-04-<tên>` | `feat(UC-04): ...` hoặc `fix(UC-04): ...` | Code, test, `tasks.md`, `design.md` | Một dev khác. Đụng vùng nhạy cảm thì thêm một người giữ vai bảo mật |
| Archive | `chore/archive-S02` | `chore: archive S02` | Chỉ kết quả của `/openspec-archive-change` | Người quản lý sprint hoặc một SA |

PR chỉ có cấu hình, công cụ hoặc tài liệu ngoài `specs/`: một người khác duyệt. Loại PR nào đụng vùng nhạy cảm cũng chạy thêm `security-reviewer`.

`main` của cả ba repo có ruleset `bao-ve-main`: cần một người duyệt, mọi góp ý đã đóng, chỉ gộp kiểu squash, push thêm thì phải duyệt lại. CI đỏ chưa bị chặn, nên người bấm gộp tự xem CI (MT-18).

## Một story đi qua sáu bước

1. **Chọn story.** Story vào sprint khi UC của nó có đủ AC kiểm được. Chưa đủ thì làm spec PR trước, story chờ sprint sau.
2. **Viết spec.** Tạo nhánh `spec/UC-04-<tên>`, chạy `/openspec-propose` (Codex: `$openspec-propose`). Tên change viết thường, không dấu, ví dụ `uc-04-nop-goi-zip`, vì OpenSpec từ chối chữ hoa. Story đụng nhiều repo thì mỗi repo một change, **cùng tên**. Story nằm ở nhiều UC thì mỗi UC một nhánh và một change.
3. **Spec PR.** Hợp đồng API ghi trong `design.md`. `openapi/openapi.yaml` chưa đổi ở bước này, vì `tests/test_contract.py` đòi file đó khớp với route theo cả hai chiều. BA và một SA duyệt.
4. **Code.** Tạo nhánh `feat/UC-04-<tên>` từ `main` sau khi spec PR đã gộp, chạy `/openspec-apply-change`. Viết test trước, tên test có mã AC.
5. **Code PR.** Một dev khác duyệt. Backend gộp trước, web và mobile gộp sau.
6. **Archive.** Cuối sprint, mỗi repo một PR gom `/openspec-archive-change` của các change đã gộp.

**Story xong khi** đủ năm điều: code PR đã gộp, CI xanh, mỗi AC có test hoặc có lý do không test, chạy được trên bản dựng từ `main`, change đã archive.

Cuối sprint đưa bản mới lên theo [shipping.md](shipping.md).

## Việc nhỏ đi đường ngắn hơn

| Loại việc | Spec PR và change | Tiêu đề PR |
|---|---|---|
| Hành vi mới hoặc đổi | Có | `feat(UC-04): ...` |
| Sửa bug cho đúng spec đang có | Không. Có test tái hiện bug, ghi mã AC | `fix(UC-04): ...` |
| Sửa chữ hoặc làm rõ câu trong `specs/`, không đổi nghĩa | Không có change. Một PR riêng, BA duyệt | `docs: ...` |
| Refactor, công cụ, tài liệu, bug kỹ thuật không thuộc UC nào | Không | `refactor: ...`, `chore: ...`, `docs: ...` |
| Sửa gấp có đổi hành vi | Code trước, gắn nhãn `needs-spec`, spec PR trong 24 giờ | `fix(UC-04): ...` |

Không chắc là bug hay đổi hành vi: tìm AC nói về chỗ đó. Có AC và code làm sai AC thì là bug. Không có AC nào, hoặc AC nói khác điều bạn muốn, thì là đổi hành vi. Code kỹ thuật không thuộc UC nào (worker, kết nối database, CI) mà chạy sai thì vẫn là bug: viết test tái hiện, tiêu đề `chore: sửa ...`, không cần spec PR.

Sửa gấp một bug đúng spec đang có thì đi đường của bug, không gắn `needs-spec`.

Nhãn `needs-spec` **chưa có trên GitHub**. Người có quyền ghi tạo một lần ở mỗi repo:

```powershell
gh label create needs-spec --description "Code đã gộp trước spec, nợ spec PR trong 24 giờ"
```

## Luật review

1. Spec PR tách khỏi code PR. Code PR chỉ được sửa `tasks.md` và `design.md` trong thư mục change.
2. PR đổi hành vi phải có mã UC ở tiêu đề và link spec PR. Thiếu thì gắn `needs-spec`.
3. Đọc spec trước, code sau. Ba câu hỏi cho spec: luồng rõ chưa, AC kiểm được không, còn thiếu ngoại lệ nào?
4. Mỗi AC có ít nhất một test. AC không có test thì `tasks.md` ghi `Không test AC-04.3: <lý do>`.
5. Gặp logic phức tạp thì hỏi: đoạn này AI đề xuất hay người quyết? Câu trả lời nằm ở bảng Quyết định trong `design.md`.

Chạy skill `review-pr` trước khi mở PR và trước khi duyệt. Skill chỉ đọc và báo, người duyệt vẫn là người.

## Ví dụ: nhận story S21

1. Tìm UC: `rg "S21\b" specs/use-cases`. Không có `rg` thì `Get-ChildItem specs/use-cases -Recurse -Filter *.md | Select-String "S21\b"`. Kết quả là `UC-04-nop-goi.md`. Câu chữ của story nằm ở sheet công việc, tab `SuperApp`. Chưa có quyền xem thì hỏi người quản lý sprint.
2. Đọc `specs/use-cases/catalog/UC-04-nop-goi.md`, `specs/entities/catalog.md`, `specs/mini-app-package.md`, và các FR mà bảng AC dẫn tới trong `R3-cms.md`, `R5-pipeline-quet-tinh.md`.
3. `repos` của UC-04 là `[backend, web]`, nên mở change cùng tên ở hai repo.

```powershell
git switch main; git pull --ff-only
git switch -c spec/UC-04-nop-goi-zip
# trong Claude Code: /openspec-propose uc-04-nop-goi-zip
npx -y @fission-ai/openspec@2.5.0 validate --all --strict
node scripts/check-trace.mjs
git add openspec specs docs
git commit -m "spec(UC-04): nop goi zip"
git push -u origin HEAD
gh pr create --title "spec(UC-04): nop goi zip"
```

4. Linh và một người trong Huy, Phúc duyệt spec PR. PR ở backend gộp trước PR ở web.
5. Sau khi gộp:

```powershell
git switch main; git pull --ff-only
git switch -c feat/UC-04-nop-goi-zip
# trong Claude Code: /openspec-apply-change uc-04-nop-goi-zip
node scripts/check-trace.mjs --change uc-04-nop-goi-zip
git add app tests openapi migrations openspec
git commit -m "feat(UC-04): nop goi zip"
git push -u origin HEAD
gh pr create --title "feat(UC-04): nop goi zip"
```

6. Một dev khác duyệt code PR. UC-04 đụng phần nhận gói và phân quyền, nên Linh hoặc Phúc duyệt thêm về bảo mật.

`demo-local` đang làm một phần UC-04. Đọc `openspec/changes/demo-local/` trước để không làm lại.

## Ví dụ: đổi luật "gói tối đa 20 MB"

Đây là đổi hành vi, dù chỉ đổi một con số.

1. Tìm mọi chỗ, bằng cả con số lẫn mã FR. Con số ở biên cũng phải đổi, ví dụ gói 21 MB ở AC-04.6.

```powershell
rg -n "20 MB|21 MB|2[01]\.000\.000|FR-5\.2\b" specs docs openspec
```

2. Sửa hết trong **một spec PR** ở backend: FR-5.2, E2 và AC-04.6 của UC-04, CT-01 trong `entities/catalog.md`, `mini-app-package.md`, cùng phần OpenSpec ở bước 3. Danh sách chỗ phải sửa cũng có ở cuối `specs/mini-app-package.md`.
3. Phần OpenSpec tuỳ luật cũ đang nằm ở đâu:
   - Đã có trong `openspec/specs/`: tạo change mới, dùng MODIFIED.
   - Còn nằm trong một change chưa archive: sửa thẳng `specs/` và `design.md` của change đó. Tạo change mới với MODIFIED thì `validate` vẫn đạt, nhưng cuối sprint `archive` từ chối vì chưa có spec gốc. Hiện giờ là trường hợp này: `demo-local` ghi luật ở `specs/catalog/spec.md` và `design.md`.
4. Con số này do QD-35 chốt, nên cùng PR đó thêm một dòng QD mới vào [decisions.md](decisions.md) và ghi mã mới vào cột Trạng thái của QD-35.
5. Web có kiểm dung lượng trước khi tải lên thì thêm một change cùng tên ở web. Mobile không dùng luật này.
6. Spec PR gộp xong mới mở code PR.
7. Cuối sprint archive.

Số PR: backend hai (spec, code), web thêm hai nếu có dùng luật. Archive nằm chung trong PR cuối sprint.

## Spec PR đụng nhiều repo

`specs/` chỉ có ở backend. Change của web hoặc mobile dẫn mã trong đó, nên **PR ở backend gộp trước**. PR ở web và mobile ghi link PR backend trong phần mô tả.

Một AC có thể cần cả hai repo mới đạt. Mỗi repo chỉ viết phần của mình và ghi "một phần" cạnh mã FR.

## Gặp chỗ chưa chốt

- Dòng `[MÂU THUẪN: MT-n]`, câu hỏi M1 đến M5, CH-01 đến CH-08: hỏi người ghi ở cột "Ai chốt" hoặc "Ai trả lời" trong [decisions.md](decisions.md). Không tự chọn một bên.
- Phải làm tiếp trong lúc chờ: ghi giả định vào `proposal.md`, chọn cách dễ đổi lại nhất.
- Có câu trả lời thì thêm hoặc sửa dòng QD. Quyết định về kiến trúc thì viết thêm ADR từ [mẫu ADR](_templates/adr.md).

# docs: cách làm và quyết định

`specs/` nói nghiệp vụ muốn gì. Thư mục này nói nhóm làm thế nào và vì sao chọn như vậy.

| Cần viết | Mẫu | Đặt ở |
|---|---|---|
| Yêu cầu nghiệp vụ | [R](../specs/business-requirements/_template.md) | `specs/business-requirements/` |
| Use case và AC | [UC](../specs/use-cases/_template.md) | `specs/use-cases/<context>/` |
| Entity, trạng thái, luật bất biến | [entity](../specs/entities/_template.md) | `specs/entities/` |
| Sơ đồ | [diagram](../specs/diagrams/_template.md) | `specs/diagrams/`, hoặc ngay trong file dùng nó |
| Thay đổi (proposal, spec, design, tasks) | `openspec/schemas/superapp/templates/`, skill `/openspec-propose` tự dùng | `openspec/changes/<tên>/` |
| Quyết định kiến trúc | [ADR](_templates/adr.md) | `docs/adr/` |
| Kiến trúc hệ thống | [HLD](_templates/hld.md) | `docs/architecture/hld.md` |
| Thiết kế một module | [LLD](_templates/lld-module.md) | `docs/architecture/<module>.md` |
| Chiến lược kiểm thử | [test](_templates/test-strategy.md) | `docs/test-strategy.md` |
| Tài liệu API | Sinh từ `openapi/openapi.yaml` bằng `scripts/gen_api_docs.py`, không sửa tay | `docs/api.html` |
| Báo cáo review, pentest, hiệu năng, đối chiếu spec | [HTML](audit-report/_template.html) | `docs/audit-report/` |

Mẫu riêng của web (màn hình CMS, hàm SDK) và mobile (tính năng Flutter) nằm ở `docs/README.md` của từng repo.

Chưa có nội dung thật thì không tạo file. Mục nào của mẫu không dùng tới thì xoá, không để trống. Con số chưa có nguồn thì ghi "chưa kiểm".

Không có mẫu PRD và SRS: hai tài liệu đó đã tách thành R, UC, AC và entity.

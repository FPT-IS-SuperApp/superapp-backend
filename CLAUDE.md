@AGENTS.md

## Riêng cho Claude Code

- Soát PR bằng skill `/review-pr`. Skill tự gọi sub-agent `spec-reviewer`, `code-reviewer`, `security-reviewer` trong `.claude/agents/`.
- `/ship-sprint` chỉ chạy khi người dùng gọi.
- Hook `.claude/hooks/ruff_on_edit.py` tự chạy ruff trên file Python vừa sửa. File có thể đổi sau khi bạn ghi, đọc lại trước lần sửa kế tiếp. Hook không thay cho hai lệnh ruff ở trên.

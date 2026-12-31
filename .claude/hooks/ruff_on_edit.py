"""Format và lint file Python mà Claude vừa sửa. Exit 2 để Claude thấy lỗi còn lại."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

path = Path(json.load(sys.stdin.buffer).get("tool_input", {}).get("file_path", "")).resolve()
if path.suffix != ".py" or not path.is_file() or not path.is_relative_to(ROOT):
    sys.exit(0)

subprocess.run(["ruff", "format", "--quiet", str(path)], cwd=ROOT)
# Bỏ qua F401: import thường được thêm trước đoạn code dùng tới nó.
check = ["ruff", "check", "--fix", "--quiet", "--ignore", "F401", str(path)]
result = subprocess.run(check, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
if result.returncode:
    print(result.stdout + result.stderr, file=sys.stderr)
    sys.exit(2)

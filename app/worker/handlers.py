from collections.abc import Callable
from typing import Any

from sqlalchemy.orm import Session

# Đăng ký hàm xử lý theo Job.type, ví dụ: {"review_package": review_package}.
# Không gọi session.commit() trong handler: worker tự commit cùng trạng thái job.
HANDLERS: dict[str, Callable[[Session, dict[str, Any]], None]] = {}

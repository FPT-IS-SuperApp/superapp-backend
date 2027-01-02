"""Sinh docs/api.html từ openapi/openapi.yaml.

Chạy: uv run python scripts/gen_api_docs.py
"""

import json
from html import escape
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "openapi" / "openapi.yaml"
OUTPUT = ROOT / "docs" / "api.html"
METHODS = ("get", "post", "put", "patch", "delete")
GROUPS = {"system": "Hệ thống", "auth": "Đăng nhập"}

CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#1c2430;--mut:#566173;--line:#d9dee6;--link:#1f5fa8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,sans-serif}
.page{display:grid;grid-template-columns:280px minmax(0,1fr);max-width:1240px;margin:auto}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:24px 16px;font-size:14px}
nav a{display:block;padding:5px 8px;border-radius:5px;overflow-wrap:anywhere}
nav a:hover{background:var(--line)}nav b{display:block;margin:16px 8px 4px}
main{padding:24px;min-width:0}a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
h1{font-size:28px;margin:0 0 8px}h2{font-size:22px;margin:36px 0 12px}h3{font-size:17px;margin:0}
h4{font-size:15px;margin:18px 0 6px}p{margin:6px 0;max-width:75ch}.mut{color:var(--mut)}
article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 20px;
  margin:0 0 16px;scroll-margin-top:16px}
code,pre{font-family:Consolas,monospace;font-size:14px}h3 code{font-size:16px}
pre{background:#1c2430;color:#eef2f7;padding:12px 14px;border-radius:6px;
  overflow-x:auto;margin:6px 0}
.m{display:inline-block;min-width:52px;padding:1px 7px;margin-right:6px;border-radius:4px;
  color:#fff;text-align:center;font:600 12px/1.7 Consolas,monospace}
.get{background:#1f5fa8}.post{background:#23705f}.put,.patch{background:#94560c}.delete{background:#b42318}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px}
th,td{text-align:left;padding:7px 10px;border-top:1px solid var(--line);vertical-align:top}
th{color:var(--mut)}
@media(max-width:800px){.page{display:block}nav{position:static;height:auto}}
"""


def ref_name(schema: dict) -> str:
    return schema["$ref"].rsplit("/", 1)[-1]


def type_html(schema: dict) -> str:
    if "$ref" in schema:
        name = escape(ref_name(schema))
        return f'<a href="#schema-{name}">{name}</a>'
    if "const" in schema:
        return f"<code>{escape(json.dumps(schema['const']))}</code>"
    if "enum" in schema:
        return " | ".join(f"<code>{escape(str(value))}</code>" for value in schema["enum"])
    if schema.get("type") == "array":
        return f"mảng của {type_html(schema['items'])}"
    kinds = schema.get("type", "object")
    text = " hoặc ".join(kinds) if isinstance(kinds, list) else kinds
    return escape(f"{text} ({schema['format']})" if "format" in schema else text)


def example(schema: dict, schemas: dict):
    if "$ref" in schema:
        return example(schemas[ref_name(schema)], schemas)
    for key in ("example", "const"):
        if key in schema:
            return schema[key]
    if "enum" in schema:
        return schema["enum"][0]
    kind = schema.get("type", "object")
    kind = kind[0] if isinstance(kind, list) else kind
    if kind == "array":
        return [example(schema["items"], schemas)]
    if kind == "object":
        return {k: example(v, schemas) for k, v in schema.get("properties", {}).items()}
    if schema.get("format") == "date-time":
        return "2027-01-02T10:00:00Z"
    return {"integer": 1, "number": 1.5, "boolean": True}.get(kind, "string")


def table(headers: list[str], rows: list[list[str]]) -> str:
    head = "".join(f"<th>{header}</th>" for header in headers)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return f'<div class="scroll"><table><tr>{head}</tr>{body}</table></div>'


def content_html(content: dict, schemas: dict) -> str:
    return "".join(
        f"<p>{escape(media)}: {type_html(body['schema'])}</p>"
        f"<pre>{escape(json.dumps(example(body['schema'], schemas), ensure_ascii=False, indent=2))}"
        "</pre>"
        for media, body in content.items()
    )


def operation_html(method: str, path: str, operation: dict, spec: dict) -> str:
    schemas = spec["components"]["schemas"]
    secured = operation.get("security", spec.get("security"))
    parts = [
        f'<article id="{escape(operation["operationId"])}">',
        f'<h3><span class="m {method}">{method.upper()}</span><code>{escape(path)}</code></h3>',
        f"<p>{escape(operation['summary'])}</p>",
    ]
    if "description" in operation:
        parts.append(f"<p>{escape(operation['description'])}</p>")
    auth = "Cần header <code>Authorization: Bearer &lt;accessToken&gt;</code>."
    parts.append(
        f'<p class="mut">{auth if secured else "Không cần token."} '
        f"operationId: <code>{escape(operation['operationId'])}</code></p>"
    )
    if parameters := operation.get("parameters"):
        rows = [
            [
                f"<code>{escape(item['name'])}</code>",
                escape(item["in"]),
                type_html(item["schema"]),
                "Có" if item.get("required") else "Không",
                escape(item.get("description", "")),
            ]
            for item in parameters
        ]
        parts.append("<h4>Tham số</h4>")
        parts.append(table(["Tên", "Vị trí", "Kiểu", "Bắt buộc", "Ý nghĩa"], rows))
    if "requestBody" in operation:
        parts.append("<h4>Dữ liệu gửi lên</h4>")
        parts.append(content_html(operation["requestBody"]["content"], schemas))
    rows = [
        [
            f"<b>{escape(str(status))}</b>",
            escape(response["description"]),
            ", ".join(type_html(body["schema"]) for body in response.get("content", {}).values())
            or "Không có nội dung",
        ]
        for status, response in operation["responses"].items()
    ]
    parts.append("<h4>Kết quả</h4>")
    parts.append(table(["HTTP", "Khi nào", "Dữ liệu"], rows))
    for status, response in operation["responses"].items():
        if str(status).startswith("2") and "content" in response:
            parts.append(f"<h4>Ví dụ kết quả {escape(str(status))}</h4>")
            parts.append(content_html(response["content"], schemas))
    return "".join([*parts, "</article>"])


def schema_html(name: str, schema: dict) -> str:
    required = schema.get("required", [])
    rows = [
        [
            f"<code>{escape(field)}</code>",
            type_html(detail),
            "Có" if field in required else "Không",
            escape(detail.get("description", "")),
        ]
        for field, detail in schema.get("properties", {}).items()
    ]
    return (
        f'<article id="schema-{escape(name)}"><h3>{escape(name)}</h3>'
        + table(["Trường", "Kiểu", "Luôn có", "Ý nghĩa"], rows)
        + "</article>"
    )


def render(spec: dict) -> str:
    groups: dict[str, list[tuple[str, str, dict]]] = {}
    for path, item in spec["paths"].items():
        for method in METHODS:
            if method in item:
                tag = item[method].get("tags", ["khác"])[0]
                groups.setdefault(tag, []).append((method, path, item[method]))
    schemas = spec["components"]["schemas"]
    nav, main = [], []
    for tag, operations in groups.items():
        title = escape(GROUPS.get(tag, tag))
        nav.append(f"<b>{title}</b>")
        main.append(f"<h2>{title}</h2>")
        for method, path, operation in operations:
            nav.append(
                f'<a href="#{escape(operation["operationId"])}">'
                f'<span class="m {method}">{method.upper()}</span>{escape(path)}</a>'
            )
            main.append(operation_html(method, path, operation, spec))
    nav.append("<b>Kiểu dữ liệu</b>")
    main.append("<h2>Kiểu dữ liệu</h2>")
    for name, schema in schemas.items():
        nav.append(f'<a href="#schema-{escape(name)}">{escape(name)}</a>')
        main.append(schema_html(name, schema))
    title = escape(spec["info"]["title"])
    return (
        "<!DOCTYPE html>\n"
        "<!-- Sinh từ openapi/openapi.yaml bằng scripts/gen_api_docs.py. Không sửa tay. -->\n"
        '<html lang="vi"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f"<title>{title}</title><style>{CSS}</style></head>\n"
        f'<body><div class="page"><nav aria-label="Danh sách API">{chr(10).join(nav)}</nav>\n'
        f"<main><h1>{title}</h1>"
        f'<p class="mut">Phiên bản {escape(spec["info"]["version"])}. '
        "Địa chỉ khi chạy local: <code>http://localhost:8000</code>. "
        "Trang này được sinh từ <code>openapi/openapi.yaml</code>.</p>\n"
        f"{chr(10).join(main)}</main></div></body></html>\n"
    )


def load_spec() -> dict:
    return yaml.safe_load(SPEC.read_text(encoding="utf-8"))


if __name__ == "__main__":
    OUTPUT.write_text(render(load_spec()), encoding="utf-8", newline="\n")
    print(f"Đã ghi {OUTPUT.relative_to(ROOT)}")

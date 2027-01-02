from pathlib import Path

import yaml

from app.api.main import app
from scripts.gen_api_docs import OUTPUT, load_spec, render

SPEC = Path(__file__).parents[1] / "openapi" / "openapi.yaml"


def operations(spec: dict) -> dict:
    return {
        (method, path): (operation["operationId"], set(operation["responses"]))
        for path, item in spec["paths"].items()
        for method, operation in item.items()
        if method in {"get", "post", "put", "patch", "delete"}
    }


def properties(spec: dict) -> dict:
    return {
        name: (set(schema.get("properties", {})), set(schema.get("required", [])))
        for name, schema in spec["components"]["schemas"].items()
    }


def test_app_matches_openapi_file():
    written = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    generated = app.openapi()

    assert operations(generated) == operations(written)
    assert properties(generated) == properties(written)


def test_api_docs_match_openapi_file():
    message = "Chạy: uv run python scripts/gen_api_docs.py"
    assert OUTPUT.read_text(encoding="utf-8") == render(load_spec()), message

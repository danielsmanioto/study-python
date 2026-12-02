import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src" / "hexagonal_clima"
IO_LIBS = {"requests", "sqlite3", "fastapi", "uvicorn", "httpx", "pydantic"}


def imports(path: Path) -> set[str]:
    found: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            found |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module)
    return found


@pytest.mark.parametrize("layer", ["domain", "application"])
def test_inner_layers_have_no_io_imports(layer: str) -> None:
    for file in (SRC / layer).rglob("*.py"):
        used = {m.split(".")[0] for m in imports(file)}
        assert not used & IO_LIBS, f"{file.name} importa {used & IO_LIBS}"


def test_domain_does_not_import_outer_layers() -> None:
    for file in (SRC / "domain").rglob("*.py"):
        bad = [m for m in imports(file) if ".application" in m or ".infrastructure" in m]
        assert not bad, f"{file.name}: {bad}"


def test_application_does_not_import_infrastructure() -> None:
    for file in (SRC / "application").rglob("*.py"):
        bad = [m for m in imports(file) if ".infrastructure" in m]
        assert not bad, f"{file.name}: {bad}"

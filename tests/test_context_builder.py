from pathlib import Path

import pytest

from ai_workstation.context_builder import (
    build_context,
    context_is_current,
    discover_context_files,
    write_context,
)


def test_discover_context_files_sorts_modules_and_excludes_generated_file(
    tmp_path: Path,
) -> None:
    (tmp_path / "02-python.md").write_text("Python", encoding="utf-8")
    (tmp_path / "00-role.md").write_text("Role", encoding="utf-8")
    (tmp_path / "AI_CONTEXT.md").write_text("Generated", encoding="utf-8")

    files = discover_context_files(tmp_path)

    assert [path.name for path in files] == ["00-role.md", "02-python.md"]


def test_build_context_combines_modules_in_order(tmp_path: Path) -> None:
    (tmp_path / "00-role.md").write_text("# Role\n\nSenior engineer.", encoding="utf-8")
    (tmp_path / "01-python.md").write_text(
        "# Python\n\nUse type hints.",
        encoding="utf-8",
    )

    result = build_context(tmp_path)

    assert result.content.index("# Role") < result.content.index("# Python")
    assert "Do not edit it manually" in result.content
    assert result.output_path == tmp_path / "AI_CONTEXT.md"


def test_write_context_and_current_check(tmp_path: Path) -> None:
    (tmp_path / "00-role.md").write_text("# Role", encoding="utf-8")
    result = build_context(tmp_path)

    assert context_is_current(result) is False

    write_context(result)

    assert context_is_current(result) is True


def test_empty_context_module_is_rejected(tmp_path: Path) -> None:
    (tmp_path / "00-role.md").write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="Context module is empty"):
        build_context(tmp_path)


def test_missing_context_modules_are_rejected(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="No context modules found"):
        discover_context_files(tmp_path)

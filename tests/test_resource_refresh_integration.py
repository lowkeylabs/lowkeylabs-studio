"""RF.2: refresh precedes presentation and degrades safely offline."""

from pathlib import Path

import pytest
from tests_presentation_support import render_template

from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.resource_refresh_integration import (
    refresh_diagnostics,
    refresh_notebook_resources,
)


def workspace(tmp_path: Path) -> tuple[Path, Path, Path]:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    source = tmp_path / "originals"
    source.mkdir()
    (source / "project.xs").write_bytes(b"new project")
    (tmp_path / "studio.toml").write_text('[sources.projects]\npath = "originals"\n')
    entry = tmp_path / "notebook" / "entry"
    entry.mkdir(parents=True)
    host = entry / "index.qmd"
    host.write_text(
        "---\ntitle: Example\nstudio-resources:\n"
        "- id: 1\n  type: project\n  filename: project.xs\n"
        "  source: projects\n  source-path: project.xs\n  refresh: true\n"
        "- id: 2\n  type: project\n  filename: archived.xs\n"
        "  source: projects\n  source-path: archived.xs\n  refresh: false\n"
        "---\nAuthored body\n"
    )
    (entry / "project.xs").write_bytes(b"old project")
    (entry / "archived.xs").write_bytes(b"archived")
    return host, source, entry


def test_refresh_before_project_presentation(tmp_path: Path) -> None:
    host, source, entry = workspace(tmp_path)
    before = host.read_bytes()
    output = render_template(host)
    assert "project.xs" in output
    assert (entry / "project.xs").read_bytes() == b"new project"
    assert (entry / "archived.xs").read_bytes() == b"archived"
    assert (source / "project.xs").read_bytes() == b"new project"
    assert host.read_bytes() == before


def test_missing_configuration_preserves_local_copy(tmp_path: Path) -> None:
    host, _, entry = workspace(tmp_path)
    (tmp_path / "studio.toml").unlink()
    before = host.read_bytes()
    with pytest.warns(
        UserWarning,
        match="Resource refresh unavailable",
    ):
        output = render_template(host)
    assert "project.xs" in output
    assert (entry / "project.xs").read_bytes() == b"old project"
    assert host.read_bytes() == before
    outcomes = refresh_notebook_resources(host, read_frontmatter(host))
    assert outcomes[0].result.status == "unavailable"
    assert outcomes[1].result.status == "disabled"
    assert "originals" not in " ".join(refresh_diagnostics(outcomes))


def test_refresh_is_independent_of_presentation_visibility(tmp_path: Path) -> None:
    host, _, entry = workspace(tmp_path)
    host.write_text(
        host.read_text().replace(
            "title: Example",
            "title: Example\nstudio-presentation:\n  "
            "sections:\n    project-files:\n      enabled: false",
        )
    )
    output = render_template(host)
    assert "## Project files" not in output
    assert (entry / "project.xs").read_bytes() == b"new project"


def test_missing_original_preserves_local_and_other_resources(tmp_path: Path) -> None:
    host, source, entry = workspace(tmp_path)
    (source / "project.xs").unlink()
    with pytest.warns(
        UserWarning,
        match="Resource refresh unavailable",
    ):
        output = render_template(host)
    assert "project.xs" in output
    assert "archived.xs" in output
    assert (entry / "project.xs").read_bytes() == b"old project"
    assert (entry / "archived.xs").read_bytes() == b"archived"


def test_unmodified_source_is_noop(tmp_path: Path) -> None:
    host, _, entry = workspace(tmp_path)
    (entry / "project.xs").write_bytes(b"new project")
    before = (entry / "project.xs").stat().st_mtime_ns
    outcomes = refresh_notebook_resources(host, read_frontmatter(host))
    assert outcomes[0].result.status == "unchanged"
    assert (entry / "project.xs").stat().st_mtime_ns == before


def test_disabled_resources_do_not_load_configuration(tmp_path: Path) -> None:
    host, _, entry = workspace(tmp_path)
    host.write_text(host.read_text().replace("refresh: true", "refresh: false"))
    (tmp_path / "studio.toml").write_text("invalid toml = [")
    outcomes = refresh_notebook_resources(host, read_frontmatter(host))
    assert all(item.result.status == "disabled" for item in outcomes)
    assert (entry / "project.xs").read_bytes() == b"old project"

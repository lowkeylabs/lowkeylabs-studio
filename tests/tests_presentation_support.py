"""Execute the production template's Python cells without a Quarto process."""

import io
import re
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


def render_template(host: Path, *, gallery_first: bool = False) -> str:
    template = Path(__file__).resolve().parents[1] / "notebook" / "_template.qmd"
    cells = re.findall(r"^```\{python\}\n(.*?)^```$", template.read_text(), re.M | re.S)
    assert len(cells) >= 5
    if gallery_first:
        cells[1], cells[2] = cells[2], cells[1]
    namespace: dict[str, object] = {}
    output = io.StringIO()
    with patch.object(Path, "cwd", return_value=host.parent), redirect_stdout(output):
        for cell in cells:
            exec(compile(cell, str(template), "exec"), namespace)
    return output.getvalue()

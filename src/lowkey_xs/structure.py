"""Canvas and artwork inventory, preserving native relationships."""

from lowkey_xs.archive import XSArchive
from lowkey_xs.models import Artwork
from lowkey_xs.records import Record, record, sequence, string


def read_artwork(archive: XSArchive, cid: str, meta: Record) -> tuple[Artwork, ...]:
    layout = record(meta.get("chunkLayout") or {})
    indexes = layout.get("chunkIndexes")
    prefix = f"canvases/{cid}/displays-"
    names = (
        [f"{prefix}{index}.json" for index in sequence(indexes)]
        if indexes is not None
        else [n for n in archive.names if n.startswith(prefix) and n.endswith(".json")]
    )
    groups = record(meta.get("groupData") or {})
    layers = record(meta.get("layerData") or {})
    result: list[Artwork] = []
    seen: set[str] = set()

    def visit(raw: Record, parents: tuple[str, ...], visible: bool) -> None:
        ident = string(raw.get("id"))
        if ident in seen or len(parents) > 20:
            raise ValueError(f"Duplicate or recursive artwork: {ident}")
        seen.add(ident)
        tags = sequence(raw.get("groupTags") or [])
        visible = (
            visible
            and raw.get("visible") is not False
            and raw.get("visibleState") is not False
            and all(
                record(groups.get(string(tag), {})).get("visible") is not False
                for tag in tags
            )
        )
        layer = raw.get("layerTag")
        if isinstance(layer, str):
            visible = (
                visible and record(layers.get(layer, {})).get("visible") is not False
            )
        result.append(Artwork(ident, raw, parents, visible))
        if raw.get("type") == "COMPONENT":
            children = raw.get("flattenDisplayJSON")
            if children is None and raw.get("flattenDisplayJSONRef") is not None:
                children = archive.json(string(raw["flattenDisplayJSONRef"]))
            for child in sequence(children):
                visit(record(child), (*parents, ident), visible)

    for name in names:
        for item in sequence(archive.object(name).get("displays")):
            visit(record(item), (), meta.get("hidden") is not True)
    return tuple(result)

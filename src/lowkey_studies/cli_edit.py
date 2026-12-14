"""Single-entry, loopback-only visual metadata editor."""

import html
import json
import os
import re
import secrets
import tempfile
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
from pathlib import Path
from typing import cast
from urllib.parse import parse_qs, urlsplit

import click
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.frontmatter import edit_frontmatter, read_frontmatter
from lowkey_studies.local_image import local_image
from lowkey_studies.resource_metadata import validate_url
from lowkey_studies.source_association import read_association
from lowkey_xs import extract_project

ENTRY = (
    "title",
    "subtitle",
    "description",
    "abstract-title",
    "abstract",
    "author",
    "date",
    "date-modified",
    "categories",
    "image",
    "image-alt",
)
RESOURCE = (
    "title",
    "type",
    "id-name",
    "url",
    "url-parent",
    "note",
    "image-alt",
    "source",
    "source-path",
    "refresh",
)
PROTECTED = ("id", "filename", "provider", "provider-id", "canvases")
COLLECTION = "studio-resources"
MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".bmp": "image/bmp",
}
VIDEO_MIME = {".mp4": "video/mp4", ".webm": "video/webm"}


def youtube_id(value: object) -> str | None:
    try:
        parts = urlsplit(validate_url(value))
    except ValueError:
        return None
    identifier = ""
    if parts.hostname == "youtu.be":
        identifier = parts.path.strip("/")
    elif parts.hostname in {"youtube.com", "www.youtube.com", "m.youtube.com"}:
        if parts.path == "/watch":
            identifier = parse_qs(parts.query).get("v", [""])[0]
        elif parts.path.startswith(("/embed/", "/shorts/")):
            identifier = parts.path.split("/")[-1]
    return identifier if re.fullmatch(r"[A-Za-z0-9_-]{11}", identifier) else None


def video_preview(resource: dict[str, object], index: int) -> str:
    filename = resource.get("filename")
    if isinstance(filename, str) and Path(filename).suffix.lower() in VIDEO_MIME:
        return f'<video controls preload="metadata" src="/video/{index}"></video>'
    identifier = youtube_id(resource.get("url"))
    if identifier:
        return (
            '<iframe class="video-preview" title="YouTube video preview" '
            f'src="https://www.youtube-nocookie.com/embed/{identifier}" '
            'loading="lazy" allowfullscreen></iframe>'
        )
    try:
        url = validate_url(resource.get("url"))
    except ValueError:
        return "<p>Video unavailable</p>"
    return (
        f'<a href="{html.escape(url, quote=True)}" target="_blank" '
        'rel="noopener noreferrer">Open video</a>'
    )


def dump(value: object) -> str:
    stream = StringIO()
    YAML().dump(value, stream)  # pyright: ignore[reportUnknownMemberType]
    return stream.getvalue()


def mapping(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError("Expected a YAML mapping")
    result = cast(dict[object, object], value)
    if not all(isinstance(key, str) for key in result):
        raise ValueError("Expected string keys")
    return cast(dict[str, object], result)


def records(metadata: dict[str, object]) -> list[dict[str, object]]:
    value = metadata.get(COLLECTION, [])
    if not isinstance(value, list):
        raise ValueError("Expected a resource list")
    return [mapping(item) for item in cast(list[object], value)]


def extra(data: dict[str, object], reserved: tuple[str, ...]) -> str:
    values = {key: value for key, value in data.items() if key not in reserved}
    return dump(values) if values else ""


def apply_fields(
    data: dict[str, object],
    changes: dict[str, object],
    fields: tuple[str, ...],
    protected: tuple[str, ...],
) -> None:
    for key, value in changes.items():
        if key == "refresh" and key in fields:
            if type(value) is not bool:
                raise ValueError("Refresh must be Boolean")
            data[key] = value
            continue
        if not isinstance(value, str):
            raise ValueError("Expected text field")
        if key == "additional":
            yaml = YAML(typ="safe")
            parsed: object = yaml.load(  # pyright: ignore[reportUnknownMemberType]
                value
            )
            additions = {} if parsed is None else mapping(parsed)
            reserved = (*fields, *protected)
            if any(k.casefold() in {r.casefold() for r in reserved} for k in additions):
                raise ValueError("Additional YAML conflicts with recognized fields")
            for old in tuple(data):
                if old not in reserved and old not in additions:
                    del data[old]
            for k, v in additions.items():
                if k not in data or data[k] != v:
                    data[k] = v
        elif key not in fields:
            raise ValueError(f"Unsupported field: {key}")
        elif not value.strip():
            data.pop(key, None)
        elif key in ("url", "url-parent"):
            data[key] = validate_url(value.strip())
        elif key == "categories":
            data[key] = [v.strip() for v in value.splitlines() if v.strip()]
        elif key == "image" and value == "false":
            data[key] = False
        else:
            data[key] = value


def canvas_names(resource: dict[str, object], folder: Path) -> tuple[str, ...]:
    """Read unique user-visible canvas names from a colocated XS project."""
    filename = resource.get("filename")
    if not isinstance(filename, str) or not filename.lower().endswith(".xs"):
        return ()
    if Path(filename).name != filename or any(c in filename for c in ("\\", "\0")):
        return ()
    path = folder / filename
    if path.is_symlink() or not path.is_file():
        return ()
    try:
        project = extract_project(path)
    except ValueError, OSError:
        return ()
    names: list[str] = []
    for index, canvas in enumerate(project.canvases, 1):
        name = canvas.raw.get("title")
        names.append(
            name.strip()
            if isinstance(name, str) and name.strip()
            else f"Canvas {index}"
        )
    return tuple(names)


def canvas_annotations(resource: dict[str, object]) -> dict[str, dict[str, object]]:
    raw = resource.get("canvases", [])
    if not isinstance(raw, list):
        raise ValueError("Canvas annotations must be a list")
    result: dict[str, dict[str, object]] = {}
    for item in cast(list[object], raw):
        annotation = mapping(item)
        name = annotation.get("name")
        if not isinstance(name, str) or not name.strip() or name in result:
            raise ValueError("Invalid or duplicate canvas annotation name")
        result[name] = annotation
    return result


def apply_canvas_edits(
    resource: dict[str, object],
    changes: object,
    folder: Path,
    images: list[dict[str, object]],
) -> None:
    names = canvas_names(resource, folder)
    if len(set(names)) != len(names):
        raise ValueError("Duplicate XS canvas names; cannot edit associations")
    existing = canvas_annotations(resource)
    updates = mapping(changes)
    if any(name not in names for name in updates):
        raise ValueError("Unknown XS canvas name")
    valid_ids = {item.get("id") for item in images if type(item.get("id")) is int}
    for name, value in updates.items():
        fields = mapping(value)
        if not fields or not set(fields) <= {"images", "notes"}:
            raise ValueError("Invalid canvas fields")
        previous = existing.get(name, {})
        previous_ids = previous.get("images", [])
        if not isinstance(previous_ids, list):
            raise ValueError("Invalid existing canvas image IDs")
        raw_ids = fields.get(
            "images", ", ".join(str(v) for v in cast(list[object], previous_ids))
        )
        note = fields.get("notes", previous.get("notes", ""))
        if not isinstance(raw_ids, str) or not isinstance(note, str):
            raise ValueError("Canvas images and notes must be text")
        pieces = [part.strip() for part in raw_ids.split(",") if part.strip()]
        if any(not part.isdecimal() for part in pieces):
            raise ValueError("Image IDs must be comma-separated integers")
        ids = [int(part) for part in pieces]
        if len(ids) != len(set(ids)) or any(
            identifier not in valid_ids for identifier in ids
        ):
            raise ValueError("Duplicate or unknown image resource ID")
        annotation = existing.get(name, {"name": name}).copy()
        if ids:
            annotation["images"] = ids
        else:
            annotation.pop("images", None)
        if note.strip():
            annotation["notes"] = note
        else:
            annotation.pop("notes", None)
        if len(annotation) > 1:
            existing[name] = annotation
        else:
            existing.pop(name, None)
    if existing:
        resource["canvases"] = list(existing.values())
    else:
        resource.pop("canvases", None)


def update_document(
    source: bytes, changes: dict[str, object], *, folder: Path | None = None
) -> bytes:
    def edit(metadata: dict[str, object]) -> None:
        for key, value in changes.items():
            if key == "entry":
                fields = mapping(value)
                if "image" in fields:
                    image = fields["image"]
                    if isinstance(image, str) and image.strip() and image != "false":
                        if folder is None or local_image(folder, image) is None:
                            raise ValueError("Page image needs an existing local file")
                apply_fields(metadata, fields, ENTRY, (COLLECTION,))
            elif key == "resources":
                items = records(metadata)
                for index, fields in mapping(value).items():
                    if not index.isdecimal() or int(index) >= len(items):
                        raise ValueError("Invalid resource index")
                    record = items[int(index)]
                    apply_fields(record, mapping(fields), RESOURCE, PROTECTED)
                    read_association(record)
            elif key == "canvases":
                if folder is None:
                    raise ValueError("Canvas editing requires a local folder")
                items = records(metadata)
                images = [item for item in items if item.get("type") == "image"]
                for index, fields in mapping(value).items():
                    if not index.isdecimal() or int(index) >= len(items):
                        raise ValueError("Invalid project resource index")
                    record = items[int(index)]
                    if record.get("type") != "project":
                        raise ValueError("Canvas edits require a project resource")
                    apply_canvas_edits(record, fields, folder, images)
            else:
                raise ValueError("Unknown edit section")

    return edit_frontmatter(source, edit)


def field(group: str, key: str, value: object) -> str:
    if key == "refresh":
        checked = " checked" if value is True else ""
        return (
            f'<label>refresh <input type="checkbox" data-group="{group}" '
            f'data-key="refresh"{checked}></label>'
        )
    if isinstance(value, list):
        value = "\n".join(str(v) for v in cast(list[object], value))
    text = "false" if value is False else "" if value is None else str(value)
    rows = 5 if key in {"additional", "abstract", "note", "description"} else 1
    return (
        f'<label>{html.escape(key)}<textarea data-group="{group}" '
        f'data-key="{key}" rows="{rows}">{html.escape(text)}</textarea></label>'
    )


def page(path: Path, metadata: dict[str, object], token: str) -> bytes:
    parts = [
        "<!doctype html><meta charset=utf-8><title>Studio editor</title>",
        "<style>body{font:16px system-ui;max-width:1200px;"
        "margin:auto;padding:24px}"
        "label{display:block;margin:8px 0}textarea{display:block;width:100%;"
        "box-sizing:border-box;font:inherit}"
        "article{display:grid;grid-template-columns:"
        "minmax(160px,30%) 1fr;gap:24px;border-top:1px solid #aaa;padding:20px 0}"
        "video,.video-preview{width:100%;max-width:320px;"
        "aspect-ratio:16/9;border:0}"
        "img{max-width:100%;max-height:440px;object-fit:contain}"
        "header{position:sticky;"
        "top:0;background:white;padding:12px}button{padding:10px}</style>",
        '<header><button id="save" class="save">Save changes</button> '
        '<span id="status" class="status" role="status"></span></header>',
        f"<h1>{html.escape(str(path.parent.name))}</h1><h2>Entry metadata</h2>",
    ]
    parts.extend(field("entry", k, metadata.get(k)) for k in ENTRY)
    parts.append(field("entry", "additional", extra(metadata, (*ENTRY, COLLECTION))))
    parts.append("<h2>Studio resources</h2>")
    for i, resource in enumerate(records(metadata)):
        parts.append("<article><div>")
        filename = resource.get("filename")
        if resource.get("type") == "image":
            asset = local_image(path.parent, filename)
            if asset is None:
                parts.append("<p>Local image unavailable</p>")
            else:
                if asset.suffix.lower() in MIME:
                    parts.append(
                        f'<a href="/image/{i}" target="_blank" rel="noopener">'
                        f'<img src="/image/{i}" alt="Resource image"></a>'
                    )
                else:
                    parts.append("<p>Local image available; preview unsupported</p>")
                escaped = html.escape(asset.name, quote=True)
                parts.append(
                    f'<p><button type="button" class="page-image" '
                    f'data-index="{i}" data-filename="{escaped}">'
                    "Use as page image</button></p>"
                )
        elif resource.get("type") == "video":
            parts.append(video_preview(resource, i))
        parts.append("</div><div>")
        identifier = html.escape(str(resource.get("id", "")))
        parts.append(f"<p><strong>Resource ID: {identifier}</strong></p>")
        name = html.escape(str(filename or "(none)"))
        parts.append(f"<p><strong>Filename (read-only):</strong> {name}</p>")
        parts.extend(field(str(i), k, resource.get(k)) for k in RESOURCE)
        if resource.get("type") == "project":
            names = canvas_names(resource, path.parent)
            if names:
                annotations = canvas_annotations(resource)
                parts.append("<h3>Canvas annotations</h3>")
                if len(names) != len(set(names)):
                    parts.append("<p>Duplicate canvas names; editing unavailable.</p>")
                else:
                    for name in names:
                        annotation = annotations.get(name, {})
                        images = annotation.get("images", [])
                        if not isinstance(images, list):
                            images = []
                        ids = ", ".join(str(v) for v in cast(list[object], images))
                        parts.append(f"<h4>Canvas: {html.escape(name)}</h4>")
                        group = html.escape(str(i), quote=True)
                        escaped_name = html.escape(name, quote=True)
                        parts.append(
                            f'<label>Image IDs <textarea rows="1"'
                            f' data-canvas-project="{group}"'
                            f' data-canvas-name="{escaped_name}"'
                            f' data-canvas-field="images">'
                            f"{html.escape(ids)}</textarea></label>"
                        )
                        parts.append(
                            f'<label>Notes <textarea rows="5"'
                            f' data-canvas-project="{group}" '
                            f'data-canvas-name="{escaped_name}"'
                            f' data-canvas-field="notes">'
                            f"{html.escape(str(annotation.get('notes', '')))}"
                            f"</textarea></label>"
                        )
        parts.append(
            field(
                str(i),
                "additional",
                extra(resource, (*RESOURCE, *PROTECTED, "canvases")),
            )
        )
        parts.append("</div></article>")
    parts.append(
        '<footer><button id="save-bottom" class="save">Save changes</button> '
        '<span class="status" role="status"></span></footer>'
    )
    parts.append(
        """<script>
const fields = [...document.querySelectorAll('textarea,input[data-key="refresh"]')];
const fieldValue = f => f.type === 'checkbox' ? f.checked : f.value;
const baseline = new Map(fields.map(f => [f, fieldValue(f)]));
const dirty = () => fields.some(f => fieldValue(f) !== baseline.get(f));
window.addEventListener('beforeunload', e => {
 if(dirty()){e.preventDefault();e.returnValue='';}
});
const getField = (group, key) => fields.find(
 f => f.dataset.group === group && f.dataset.key === key);
const image = getField('entry', 'image');
const imageButtons = [...document.querySelectorAll('.page-image')];
const refreshImage = () => {
 for(const b of imageButtons) {
  const selected = b.dataset.filename === image.value;
  b.textContent = selected ? 'Current page image' : 'Use as page image';
  b.setAttribute('aria-pressed', String(selected));
 }
};
image.addEventListener('input', refreshImage);
for(const b of imageButtons) b.onclick = () => {
 const group = b.dataset.index;
 const filename = b.dataset.filename;
 if(image.value !== filename) {
  image.value = filename;
  getField('entry', 'image-alt').value =
   getField(group, 'image-alt').value.trim() ||
   getField(group, 'title').value.trim() ||
   getField('entry', 'title').value.trim() || filename;
 }
 refreshImage();
};
refreshImage();
const saveButtons = [...document.querySelectorAll('.save')];
const status = message => {
 for(const node of document.querySelectorAll('.status')) {
  node.textContent = message;
 }
};
const save = async () => {
 const changes = {entry:{},resources:{}};
 for(const f of fields) if(fieldValue(f) !== baseline.get(f)) {
   if(f.dataset.canvasProject !== undefined) {
     const project=f.dataset.canvasProject, name=f.dataset.canvasName;
     const entry=((changes.canvases??={})[project]??={})[name]??={};
     entry[f.dataset.canvasField]=fieldValue(f);
   } else {
     const g=f.dataset.group;
     const target=g==='entry'?changes.entry:(changes.resources[g]??={});
     target[f.dataset.key]=fieldValue(f);
   }
 }
 for(const button of saveButtons) button.disabled=true;
 const submitted=new Map(fields.map(f=>[f,fieldValue(f)]));
 try {
  const response=await fetch('/save',{method:'POST',
  headers:{'Content-Type':'application/json',
  'X-Editor-Token':TOKEN},body:JSON.stringify(changes)});
  const message=await response.text();
  status(message);
  if(response.ok) for(const [f,v] of submitted) baseline.set(f,v);
 } catch(e){status(String(e));}
 finally{for(const button of saveButtons) button.disabled=false;}
};
for(const button of saveButtons) button.onclick = save;
</script>""".replace("TOKEN", json.dumps(token))
    )
    return "\n".join(parts).encode()


def serve(path: Path) -> None:
    snapshot = path.read_bytes()
    metadata = read_frontmatter(path)
    token = secrets.token_urlsafe(32)

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status: int, body: bytes, mime: str = "text/plain") -> None:
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header(
                "Content-Security-Policy",
                "default-src 'none'; img-src 'self'; "
                "style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
                "connect-src 'self'; media-src 'self'; "
                "frame-src https://www.youtube-nocookie.com; "
                "frame-ancestors 'none'",
            )
            self.end_headers()
            self.wfile.write(body)

        def valid_host(self) -> bool:
            return self.headers.get("Host") == f"127.0.0.1:{server.server_port}"

        def do_GET(self) -> None:
            if not self.valid_host():
                self.reply(403, b"Invalid host")
                return
            if self.path == "/":
                self.reply(200, page(path, metadata, token), "text/html; charset=utf-8")
                return
            try:
                prefix, index = self.path.rsplit("/", 1)
                if prefix not in {"/image", "/video"} or not index.isdecimal():
                    raise ValueError("Invalid image")
                filename = records(metadata)[int(index)].get("filename")
                if not isinstance(filename, str) or Path(filename).name != filename:
                    raise ValueError("Invalid filename")
                asset = path.parent / filename
                if asset.is_symlink() or not asset.is_file():
                    raise ValueError("Missing image")
                types = MIME if prefix == "/image" else VIDEO_MIME
                self.reply(200, asset.read_bytes(), types[asset.suffix.lower()])
            except ValueError, IndexError, KeyError, OSError:
                self.reply(404, b"Image unavailable")

        def do_POST(self) -> None:
            nonlocal snapshot, metadata
            if (
                not self.valid_host()
                or self.path != "/save"
                or self.headers.get("Origin")
                != f"http://127.0.0.1:{server.server_port}"
                or self.headers.get("X-Editor-Token") != token
            ):
                self.reply(403, b"Invalid session")
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 2_000_000:
                    raise ValueError("Invalid request length")
                changes = mapping(json.loads(self.rfile.read(length)))
                if path.is_symlink() or path.read_bytes() != snapshot:
                    self.reply(409, b"Document changed externally; restart editor")
                    return
                updated = update_document(snapshot, changes, folder=path.parent)
                if updated != snapshot:
                    fd, name = tempfile.mkstemp(dir=path.parent)
                    temp = Path(name)
                    try:
                        with os.fdopen(fd, "wb") as stream:
                            stream.write(updated)
                        temp.chmod(path.stat().st_mode & 0o777)
                        if path.is_symlink() or path.read_bytes() != snapshot:
                            raise ValueError("Document changed externally")
                        temp.replace(path)
                    finally:
                        temp.unlink(missing_ok=True)
                    snapshot = updated
                    metadata = read_frontmatter(path)
                self.reply(200, b"Saved")
            except (ValueError, OSError, YAMLError) as exc:
                self.reply(400, str(exc).encode())

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        click.echo(f"Studio editor: {url}\nPress Ctrl+C to stop.")
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def run_edit(
    repository_root: Path,
    ids: str | None,
    entry: Path | None,
    expressions: tuple[str, ...],
) -> None:
    try:
        selected = resolve_selection(
            repository_root, ids=ids, entry=entry, expressions=expressions
        )
        if len(selected) != 1:
            raise ValueError("--edit requires exactly one entry")
        path = repository_root / NOTEBOOK_ROOT / selected[0].path / "index.qmd"
        serve(path.resolve(strict=True))
    except (OSError, ValueError, YAMLError) as exc:
        raise click.ClickException(str(exc)) from exc

"""Check the public examples and their local dependencies without calling Plex."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config"


class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f"duplicate mapping key near line {node.start_mark.line + 1}")
        return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value):
    if isinstance(value, dict):
        for key, child in value.items():
            yield str(key), child
            yield from fields(child)
    elif isinstance(value, list):
        for child in value:
            yield from fields(child)


def local_file(name):
    if name.startswith("/logos/"):
        return ROOT / "overlays/images" / name.removeprefix("/logos/")
    require(name.startswith("/config/"), f"unexpected mount in {name}")
    return CONFIG / name.removeprefix("/config/")


def check_module(path, data):
    for key, value in fields(data):
        require(not re.match(r"^(trakt|radarr|sonarr)(_|$)|^mass_.*rating_update$", key),
                f"{path.name}: unsafe or obsolete key {key}")
        if key in {"delete_collections_named", "delete_below_minimum", "delete_not_scheduled",
                   "remove_overlays", "reapply_overlays"}:
            require(value is False, f"{path.name}: unexpected {key}")
        if key in {"token", "apikey"}:
            require(value in ("REPLACE_WITH_PLEX_TOKEN", "REPLACE_WITH_TMDB_API_KEY",
                              "REPLACE_WITH_MDBLIST_API_KEY"), f"{path.name}: expected placeholder")
        if key not in {"file", "text_file", "font"}:
            continue
        if "<<overlay_name>>" in value:
            targets = [value.replace("<<overlay_name>>", name) for name in data["overlays"]]
        elif "<<lang>>" in value:
            targets = [value.replace("<<lang>>", o["template"]["lang"]) for o in data["overlays"].values()]
        else:
            targets = [value]
        for target in targets:
            require(local_file(target).is_file(), f"{path.name}: missing {target}")
    templates = data.get("templates", {}).copy()
    external = data.get("external_templates", {})
    if "file" in external:
        shared = local_file(external["file"]).read_text(encoding="utf-8")
        templates.update(yaml.load(shared, Loader=Loader)["templates"])
    if "default" not in external:
        for key, calls in fields(data):
            if key != "template":
                continue
            for call in calls if isinstance(calls, list) else [calls]:
                name = call["name"] if isinstance(call, dict) else call
                require(name in templates, f"{path.name}: unknown template {name}")
    for title, body in data.get("collections", {}).items():
        require(body.get("summary"), f"{path.name}: missing summary for {title}")
    for title, group in data.get("dynamic_collections", {}).items():
        if group["type"] == "custom":
            template = templates[group["template"]]
            require(re.search(r"<<(?:value|key|key_name|custom)>>", str(template)),
                    f"{path.name}: dynamic template needs a group variable")
            keys = set(group["data"])
            variables = group["template_variables"]
            sources = set().union(*(variables.get(k, {}) for k in
                                    ("tmdb_url", "tmdb_coll", "tmdb_mov", "mdblist_url")))
            require(keys <= sources and keys <= variables["summary"].keys(),
                    f"{path.name}: incomplete source or summary in {title}")


def check_config(data, modules):
    require(set(data) <= {"libraries", "settings", "plex", "tmdb", "mdblist"},
            "unexpected top-level key, check library indentation")
    require(data["plex"]["url"] == "http://plex.example.invalid:32400", "expected placeholder Plex URL")
    require(data["plex"]["token"] == "REPLACE_WITH_PLEX_TOKEN" and
            data["tmdb"]["apikey"] == "REPLACE_WITH_TMDB_API_KEY", "expected sample credentials")
    require(data["libraries"], "no libraries")
    referenced = set()
    for name, library in data["libraries"].items():
        require(set(library) == {"collection_files"}, f"{name}: expected collections only")
        titles = set()
        for block in library["collection_files"]:
            if "default" in block:
                require(block["default"] == "cannes" and
                        block["template_variables"]["use_year_collections"] is False,
                        f"{name}: unexpected default or yearly awards")
                continue
            path = local_file(block["file"])
            module = modules[path]
            require("collections" in module or "dynamic_collections" in module,
                    f"{path.name}: expected collection file")
            duplicates = titles.intersection(module.get("collections", {}))
            require(not duplicates, f"{name}: duplicate collection names {duplicates}")
            titles.update(module.get("collections", {}))
            referenced.add(path)
    return referenced


def check_gallery():
    pages = ROOT / "docs/gallery"
    for image in ("library.jpg", "library-overlays.jpg", "social-preview.png",
                  "posterorbit-workflow.jpg", "posterorbit-person.jpg"):
        require((pages / image).is_file(), f"missing gallery image: {image}")
    originals = {p for p in (ROOT / "posters").rglob("*") if p.is_file()}
    linked = set()
    for page in ("collections", "universes", "persons"):
        text = (pages / f"{page}.md").read_text(encoding="utf-8")
        for href, src in re.findall(r'<a href="([^"]+)"><img src="([^"]+)"', text):
            original = (pages / unquote(href)).resolve()
            thumbnail = pages / unquote(src)
            require(thumbnail.is_file() and thumbnail.stem == original.stem,
                    f"{page}: preview mismatch for {original.name}")
            require(original not in linked, f"duplicate poster {original.name}")
            linked.add(original)
    require(linked == originals, "poster gallery and originals differ")
    return len(linked)


def main():
    modules = {}
    for path in sorted(CONFIG.rglob("*.yml")):
        try:
            data = yaml.load(path.read_text(encoding="utf-8"), Loader=Loader)
        except yaml.YAMLError as exc:
            raise ValueError(f"{path.name}: invalid YAML near {exc.problem_mark}") from None
        check_module(path, data)
        modules[path] = data
    full = check_config(modules[CONFIG / "config.yml"], modules)
    starter = check_config(modules[CONFIG / "config.example.yml"], modules)
    require(full == {p for p, d in modules.items() if "collections" in d or "dynamic_collections" in d},
            "full example does not cover all collection files")
    require(starter == {CONFIG / "collections/movies/starter.yml"}, "unexpected starter files")
    choices = modules[next(iter(starter))]["collections"]
    require(set(choices) == {"90 Minute Movies", "Directorial Debuts"}, "unexpected starter titles")
    short = choices["90 Minute Movies"]
    rules = short["smart_filter"]["all"]
    require(short["collection_filtering"] == "user" and rules["unplayed"] is True
            and rules["duration.lte"] == 90, "invalid watch-state or runtime filter")
    for path in (CONFIG / "lists").glob("*.txt"):
        ids = path.read_text(encoding="utf-8").splitlines()
        require(ids and len(ids) == len(set(ids)) and
                all(re.fullmatch(r"tvdb_episode:\d+_\d+_\d+", item) for item in ids),
                f"{path.name}: invalid or duplicate episode IDs")
    print(f"Checked {len(modules)} YAML files, both examples, local dependencies and episode IDs.")
    for key in ("collections", "dynamic_collections", "overlays"):
        print(f"{key}: {sum(len(d.get(key, {})) for d in modules.values())}")
    print(f"Gallery: {check_gallery()} posters with thumbnails.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Validation failed: {exc}")

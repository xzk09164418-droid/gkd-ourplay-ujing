"""Build a GKD import archive from the two checked-in subscriptions."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
RULES = [
    ("ourplay.gkd.json", 2026100601, 17, "com.excean.splay", 12, 2),
    ("ujing.gkd.json", 2026101001, 3, "com.midea.vm.washer", 2, 4),
]


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    entries = {}
    database = {"subsItems": [], "subsConfigs": [], "appConfigs": [], "categoryConfigs": []}
    for name, sid, version, package, group_count, order in RULES:
        sub = json.loads((ROOT / name).read_bytes())
        if (sub["id"], sub["version"], sub["author"]) != (sid, version, "Local rules"):
            raise ValueError(f"Unexpected subscription metadata in {name}")
        app, = sub["apps"]
        groups = app["groups"]
        if (app["id"] != package or len(groups) != group_count
                or len({g["key"] for g in groups}) != group_count
                or not all(g["rules"] for g in groups)):
            raise ValueError(f"Unexpected rule layout in {name}")
        database["subsItems"].append({"id": sid, "enable": True, "enableUpdate": False, "order": order})
        entries[f"subscription/{sid}.json"] = sub
    archive = output / "gkd-rules-update.zip"
    with ZipFile(archive, "w") as z:
        for filename, content in {"db.json": database, **entries}.items():
            item = ZipInfo(filename, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, json.dumps(content, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
                       compress_type=ZIP_DEFLATED, compresslevel=9)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with (output / "SHA256SUMS.txt").open("w", encoding="ascii", newline="\n") as f:
        f.write(f"{digest}  {archive.name}\n")
    print(f"{digest}  {archive.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    build(parser.parse_args().output)


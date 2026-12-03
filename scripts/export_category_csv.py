"""Verify the downloaded JSON/CSV files and split robots.csv by category."""

import argparse
from collections import Counter
import csv
import json
import re
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory


CATEGORY_FILES = {
    "mobile": "autonomous-mobile-robots.csv",
    "exoskeleton": "industrial-exoskeletons.csv",
    "service": "service-robots.csv",
    "cleaning": "professional-cleaning-robots.csv",
    "hand": "robot-hands.csv",
    "arm": "robot-arms-and-cobots.csv",
    "quadruped": "quadruped-robots.csv",
}


EXCLUDED_COLUMNS = re.compile(r"price|image|youtube|usd", re.IGNORECASE)


def verify_columns(columns, source):
    excluded = sorted(name for name in columns if EXCLUDED_COLUMNS.search(name))
    if excluded:
        raise ValueError(f"{source}: fields outside the public dataset: {', '.join(excluded)}")


def model_index(rows, source, humanoids=False):
    models = {}
    for row in rows:
        model_id = row.get("id")
        category = "humanoid" if humanoids else row.get("category")
        if not model_id or not category or model_id in models:
            raise ValueError(f"{source}: missing id/category or duplicate id {model_id!r}")
        models[model_id] = category
    return models


def read_pair(directory, dataset, omit_photo=False):
    json_file = directory / f"{dataset}.json"
    csv_file = directory / f"{dataset}.csv"
    with json_file.open(encoding="utf-8-sig") as stream:
        document = json.load(stream)
    meta, models = document["meta"], document["models"]
    if meta.get("license") != "CC BY 4.0" or meta.get("attribution") != "MERA Robotics, merarobotics.com":
        raise ValueError(f"{json_file}: unexpected license or attribution")
    if len(models) <= 300 or len(models) != meta.get("model_count"):
        raise ValueError(f"{json_file}: unexpected model count")
    if omit_photo:
        # The catalogue has a separate photo licence. Its asset URLs are not part of this release.
        meta["fields"].pop("image", None)
        for model in models:
            model.pop("image", None)
    verify_columns(meta.get("fields", {}).keys(), json_file)
    verify_columns({field for model in models for field in model}, json_file)
    with csv_file.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields) or "id" not in fields:
            raise ValueError(f"{csv_file}: invalid CSV header")
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"{csv_file}: a row has a different number of cells than the header")
    if omit_photo and "image" in fields:
        fields = [name for name in fields if name != "image"]
        for row in rows:
            del row["image"]
    verify_columns(fields, csv_file)

    humanoids = dataset == "humanoids"
    expected = model_index(models, json_file, humanoids)
    actual = model_index(rows, csv_file, humanoids)
    if expected != actual:
        model_id = next(i for i in expected.keys() | actual.keys() if expected.get(i) != actual.get(i))
        raise ValueError(f"{dataset}: JSON and CSV disagree on model {model_id!r}")
    return fields, rows, expected, document


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def export(source, output, public_snapshot=False):
    fields, rows, models, combined = read_pair(source, "robots", omit_photo=public_snapshot)
    _, _, humanoids, _ = read_pair(source, "humanoids")
    if not humanoids or set(humanoids) != {i for i in models if models[i] == "humanoid"}:
        raise ValueError("Humanoid ids differ between humanoids.json and robots.json")
    counts = Counter(models.values())
    declared = {name: data["model_count"] for name, data in combined["meta"]["categories"].items()}
    if dict(counts) != declared:
        raise ValueError("Category counts in robots.json disagree with the model rows")
    unknown = counts.keys() - CATEGORY_FILES.keys() - {"humanoid"}
    if unknown:
        raise ValueError(f"No public CSV filename for categories: {sorted(unknown)}")
    for category, name in CATEGORY_FILES.items():
        # A seven-category input is valid only before this directory has published cleaning records.
        if category not in counts and (category != "cleaning" or (output / name).exists()):
            raise ValueError(f"Missing category {category!r} in the combined dataset")

    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output) as temp:
        staged = Path(temp)
        if public_snapshot:
            with (staged / "robots.json").open("w", encoding="utf-8", newline="\n") as stream:
                json.dump(combined, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            write_csv(staged / "robots.csv", fields, rows)
            for name in ("humanoids.json", "humanoids.csv"):
                copyfile(source / name, staged / name)
        for category, name in CATEGORY_FILES.items():
            if category in counts:
                write_csv(staged / name, fields, (row for row in rows if row["category"] == category))
                print(f"{name}: {counts[category]} models")
        for path in staged.iterdir():
            path.replace(output / path.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data",
                        help="Directory containing robots.{json,csv} and humanoids.{json,csv}")
    parser.add_argument("--output", type=Path, help="Destination directory (defaults to source)")
    parser.add_argument("--public-snapshot", action="store_true",
                        help="Also write the four public files, omitting the online catalogue's image column")
    args = parser.parse_args()
    export(args.source, args.output or args.source, args.public_snapshot)

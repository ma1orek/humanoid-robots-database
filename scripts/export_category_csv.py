"""Verify the downloaded JSON/CSV files and split robots.csv by category."""

import argparse
import csv
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory


CATEGORY_FILES = {
    "mobile": "autonomous-mobile-robots.csv",
    "exoskeleton": "industrial-exoskeletons.csv",
    "service": "service-robots.csv",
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


def read_pair(directory, dataset):
    json_file = directory / f"{dataset}.json"
    csv_file = directory / f"{dataset}.csv"
    with json_file.open(encoding="utf-8-sig") as stream:
        document = json.load(stream)
    meta, models = document["meta"], document["models"]
    if meta.get("license") != "CC BY 4.0" or meta.get("attribution") != "MERA Robotics, merarobotics.com":
        raise ValueError(f"{json_file}: unexpected license or attribution")
    if len(models) <= 300 or len(models) != meta.get("model_count"):
        raise ValueError(f"{json_file}: unexpected model count")
    verify_columns({field for model in models for field in model}, json_file)
    with csv_file.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields) or "id" not in fields:
            raise ValueError(f"{csv_file}: invalid CSV header")
        verify_columns(fields, csv_file)
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"{csv_file}: a row has a different number of cells than the header")

    humanoids = dataset == "humanoids"
    expected = model_index(models, json_file, humanoids)
    actual = model_index(rows, csv_file, humanoids)
    if expected != actual:
        model_id = next(i for i in expected.keys() | actual.keys() if expected.get(i) != actual.get(i))
        raise ValueError(f"{dataset}: JSON and CSV disagree on model {model_id!r}")
    return fields, rows, expected


def export(source, output):
    fields, rows, models = read_pair(source, "robots")
    _, _, humanoids = read_pair(source, "humanoids")
    if not humanoids or set(humanoids) != {i for i in models if models[i] == "humanoid"}:
        raise ValueError("Humanoid ids differ between humanoids.json and robots.json")
    subsets = {category: [row for row in rows if row["category"] == category] for category in CATEGORY_FILES}
    for category, subset in subsets.items():
        if not subset:
            raise ValueError(f"Missing category {category!r} in the combined dataset")

    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output) as temp:
        for category, name in CATEGORY_FILES.items():
            path = Path(temp) / name
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(subsets[category])
        for category, name in CATEGORY_FILES.items():
            (Path(temp) / name).replace(output / name)
            print(f"{name}: {len(subsets[category])} models")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data",
                        help="Directory containing robots.{json,csv} and humanoids.{json,csv}")
    parser.add_argument("--output", type=Path, help="Destination directory (defaults to source)")
    args = parser.parse_args()
    export(args.source, args.output or args.source)

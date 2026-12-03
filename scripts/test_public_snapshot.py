import csv
import json
import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from export_category_csv import export


class PublicSnapshotTest(unittest.TestCase):
    def test_only_the_catalogue_photo_column_is_removed(self):
        data = Path(__file__).resolve().parents[1] / "data"
        with TemporaryDirectory() as temp:
            source, out = Path(temp) / "download", Path(temp) / "release"
            source.mkdir()
            for name in ("robots.json", "robots.csv", "humanoids.json", "humanoids.csv"):
                shutil.copyfile(data / name, source / name)
            raw = json.loads((source / "robots.json").read_text(encoding="utf-8-sig"))
            raw["meta"]["fields"]["image"] = "Manufacturer photo"
            raw["models"][0]["image"] = "https://example.org/photo.jpg"
            (source / "robots.json").write_text(json.dumps(raw), encoding="utf-8")
            with (source / "robots.csv").open(newline="", encoding="utf-8-sig") as stream:
                reader = csv.DictReader(stream)
                fields, rows = reader.fieldnames, list(reader)
            rows[0]["image"] = raw["models"][0]["image"]
            with (source / "robots.csv").open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=[*fields, "image"])
                writer.writeheader()
                writer.writerows(rows)

            export(source, out, public_snapshot=True)
            result = json.loads((out / "robots.json").read_text(encoding="utf-8"))
            self.assertNotIn("image", result["meta"]["fields"])
            self.assertEqual(result["models"], [{k: v for k, v in row.items() if k != "image"} for row in raw["models"]])
            with (out / "robots.csv").open(newline="", encoding="utf-8") as stream:
                self.assertEqual(list(csv.DictReader(stream)), [{k: v for k, v in row.items() if k != "image"} for row in rows])
            self.assertEqual((out / "humanoids.json").read_bytes(), (source / "humanoids.json").read_bytes())

            raw["models"][0]["price_usd"] = 100
            (source / "robots.json").write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "price_usd"):
                export(source, out, public_snapshot=True)

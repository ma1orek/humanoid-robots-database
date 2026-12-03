import csv
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from export_category_csv import CATEGORY_FILES, export


class PublicSnapshotTest(unittest.TestCase):
    def test_only_the_catalogue_photo_column_is_removed(self):
        with TemporaryDirectory() as temp:
            source, out = Path(temp) / "download", Path(temp) / "release"
            source.mkdir()
            humanoids = [{"id": f"h{i}"} for i in range(301)]
            rows = [{"id": row["id"], "category": "humanoid"} for row in humanoids]
            rows.extend({"id": key, "category": key} for key in CATEGORY_FILES)
            rows[0]["image"] = "https://example.org/photo.jpg"
            for name, models, fields in [
                ("humanoids", humanoids, ["id"]),
                ("robots", rows, ["id", "category", "image"]),
            ]:
                meta = {"license": "CC BY 4.0", "attribution": "MERA Robotics, merarobotics.com",
                        "fields": dict.fromkeys(fields, "Field description"), "model_count": len(models)}
                raw = {"meta": meta, "models": models}
                (source / f"{name}.json").write_text(json.dumps(raw), encoding="utf-8")
                with (source / f"{name}.csv").open("w", newline="", encoding="utf-8") as stream:
                    writer = csv.DictWriter(stream, fieldnames=fields)
                    writer.writeheader()
                    writer.writerows(models)

            raw = json.loads((source / "robots.json").read_text(encoding="utf-8"))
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

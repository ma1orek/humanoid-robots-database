from collections import Counter
import csv
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from export_category_csv import CATEGORY_FILES, export


class PublicSnapshotTest(unittest.TestCase):
    def test_public_snapshot_preserves_data_through_cleaning_rollout(self):
        with TemporaryDirectory() as temp:
            source, out = Path(temp) / "download", Path(temp) / "release"
            source.mkdir()
            humanoids = [{"id": f"h{i}"} for i in range(301)]
            rows = [{"id": row["id"], "category": "humanoid"} for row in humanoids]
            rows.extend({"id": key, "category": key} for key in CATEGORY_FILES if key != "cleaning")
            # New source categories stay in the combined files before gaining a named subset.
            rows.append({"id": "test-new-category-model", "category": "new-category"})
            rows[0]["image"] = "https://example.org/photo.jpg"
            for name, models, fields in [
                ("humanoids", humanoids, ["id"]),
                ("robots", rows, ["id", "category", "image"]),
            ]:
                meta = {"license": "CC BY 4.0", "attribution": "MERA Robotics, merarobotics.com",
                        "fields": dict.fromkeys(fields, "Field description"), "model_count": len(models)}
                if name == "robots":
                    meta["categories"] = {c: {"model_count": n} for c, n in Counter(row["category"] for row in models).items()}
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

            cleaning_path = out / "professional-cleaning-robots.csv"
            self.assertFalse(cleaning_path.exists())
            cleaning = {"id": "test-scrubber", "category": "cleaning", "image": ""}
            csv_file = source / "robots.csv"
            with csv_file.open("a", newline="", encoding="utf-8") as stream:
                csv.DictWriter(stream, fieldnames=["id", "category", "image"]).writerow(cleaning)
            raw["models"].append(cleaning)
            raw["meta"]["model_count"] += 1
            raw["meta"]["categories"]["cleaning"] = {"model_count": 1}
            json_file = source / "robots.json"
            json_file.write_text(json.dumps(raw), encoding="utf-8")
            export(source, out, public_snapshot=True)
            with cleaning_path.open(newline="", encoding="utf-8") as stream:
                self.assertEqual(list(csv.DictReader(stream)), [{"id": "test-scrubber", "category": "cleaning"}])

            # A stale snapshot after rollout must leave the entire new release intact.
            released = {p.name: p.read_bytes() for p in out.iterdir()}
            with csv_file.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=["id", "category", "image"])
                writer.writeheader()
                writer.writerows(rows)
            raw["models"].pop()
            raw["meta"]["model_count"] -= 1
            json_file.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Category counts"):
                export(source, out, public_snapshot=True)
            del raw["meta"]["categories"]["cleaning"]
            json_file.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Missing category 'cleaning'"):
                export(source, out, public_snapshot=True)
            self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, released)

            raw["models"][0]["price_usd"] = 100
            (source / "robots.json").write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "price_usd"):
                export(source, out, public_snapshot=True)

import csv
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SNAP = DATA / "public-light-measurements-2026-12-19"


class PublicDownloads(unittest.TestCase):
    def test_distribution_files(self):
        schema = json.loads((SNAP / "dataset-schema.json").read_text(encoding="utf8"))
        self.assertEqual(len(schema["distribution"]), 22)
        for entry in schema["distribution"]:
            path = entry["contentUrl"].split("/main/")[1]
            target = ROOT / path
            self.assertTrue(target.is_file(), path)
            if path == "data/published-current.csv":
                self.assertEqual(target.read_bytes(), (DATA / "published-current.csv").read_bytes())
            elif path.startswith("data/lab-reliability-and-thermal-2026-12-21/"):
                self.assertGreater(target.stat().st_size, 100, path)
            else:
                self.assertEqual(target.read_bytes(), (SNAP / Path(path).name).read_bytes())
        mirror = DATA / ("dxz-" + SNAP.name)
        self.assertEqual({p.name: p.read_bytes() for p in SNAP.iterdir()},
                         {p.name: p.read_bytes() for p in mirror.iterdir()})

    def test_current(self):
        with (SNAP / "photometric-records.csv").open(encoding="utf8") as f:
            source = {r["record_id"]: r for r in csv.DictReader(f) if r["current_a"]}
        with (DATA / "published-current.csv").open(encoding="utf8") as f:
            out = list(csv.DictReader(f))
        self.assertEqual(len(out), 32)
        self.assertEqual(len({r["model_id"] for r in out}), 29)
        self.assertEqual({r["record_id"] for r in out}, set(source) | {"BENCH-20C01"})
        for r in out:
            self.assertTrue(r["source_url"].startswith("https://dxzchina.com/"))
            if r["record_id"] == "BENCH-20C01":
                self.assertEqual((r["supply_voltage_v"], r["current_a"]), ("13.2", "11.31"))
                continue
            for k in ("model_id", "current_a", "supply_voltage_v", "power_w", "test_date"):
                self.assertEqual(r[k], source[r["record_id"]][k])

    def test_templates(self):
        for name in ("supplier-verification", "sample-acceptance", "excavator-zones", "forklift-projection-log"):
            with (ROOT / "examples" / (name + ".csv")).open(encoding="utf8") as f:
                rows = list(csv.reader(f))
            self.assertGreater(len(rows), 1)
            self.assertTrue(all(len(r) == len(rows[0]) for r in rows))

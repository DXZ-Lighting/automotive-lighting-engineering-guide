"""Regression tests for the v1.1.0 genuine DXZ laboratory addendum."""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V11_DIR = ROOT / "data" / "lab-reliability-and-thermal-2026-12-21"


class LabReliabilityV11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.master = json.loads((V11_DIR / "dxz-lab-reliability-and-thermal.json").read_text(encoding="utf-8"))

    def test_all_six_files_present_and_no_contact_pii(self):
        expected = {
            "lab-photometry-addendum.csv",
            "thermal-and-power-stabilization.csv",
            "voltage-12v-vs-24v-measured.csv",
            "environmental-reliability-tests.csv",
            "dxz-lab-reliability-and-thermal.json",
            "README.md",
        }
        names = {p.name for p in V11_DIR.iterdir() if p.is_file()}
        self.assertEqual(names, expected)
        for p in V11_DIR.iterdir():
            text = p.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text), p.name)
            self.assertIsNone(re.search(r"(?<!\d)1[3-9]\d{9}(?!\d)", text), p.name)
            self.assertIsNone(re.search(r"[A-Za-z]:\\", text), p.name)
            self.assertIsNone(re.search(r"\b(?:ghp|github_pat|hf)_[A-Za-z0-9]{10,}", text), p.name)
        cad_suffixes = {".dwg", ".dxf", ".step", ".stp", ".igs", ".iges", ".sldprt", ".sldasm"}
        self.assertFalse(any(p.suffix.lower() in cad_suffixes for p in V11_DIR.rglob("*") if p.is_file()))

    def test_row_counts_match_master_json(self):
        mapping = {
            "lab-photometry-addendum.csv": "lab_photometry_addendum",
            "thermal-and-power-stabilization.csv": "thermal_and_power_stabilization",
            "voltage-12v-vs-24v-measured.csv": "voltage_12v_vs_24v_measured",
            "environmental-reliability-tests.csv": "environmental_reliability_tests",
        }
        for fname, key in mapping.items():
            with (V11_DIR / fname).open(encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), len(self.master["tables"][key]), fname)
        self.assertEqual(self.master["counts"]["models"], 14)
        self.assertEqual(self.master["counts"]["new_models_not_in_v1"], 11)
        self.assertEqual(self.master["counts"]["cross_verified_v1_models"], 3)
        self.assertEqual(self.master["counts"]["voltage_12v_vs_24v_rows"], 2)

    def test_measured_12v_vs_24v_present(self):
        with (V11_DIR / "voltage-12v-vs-24v-measured.csv").open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual({r["nominal_system_v"] for r in rows}, {"12V", "24V"})
        self.assertEqual({r["model_id"] for r in rows}, {"DXZ-B-034-Round"})
        for r in rows:
            self.assertEqual(r["evidence_status"], "measured_inhouse_power_analyzer")


if __name__ == "__main__":
    unittest.main()

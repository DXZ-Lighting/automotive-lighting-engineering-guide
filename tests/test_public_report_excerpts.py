import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "public-report-excerpts-2026-12-18" / "dxz-public-report-excerpts.json"


class PublicReportExcerptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_sources_are_bound_to_retrieved_public_pages(self):
        sources = self.data["sources"]
        self.assertEqual([item["wordpress_page_id"] for item in sources], [5138, 4684])
        for item in sources:
            self.assertEqual(item["wordpress_status_at_capture"], "publish")
            self.assertEqual(item["retrieved_on"], "2026-12-18")
            self.assertTrue(item["url"].startswith("https://dxzchina.com/dxz-laboratory/research-library/"))
        expected = {
            "DXZ-LAB-OFFROAD-WP5138": "f673a76989485815e402fa3baee0e0dd23c0980b7e8dc06d52fd0f9e7edb4243",
            "DXZ-LAB-REPEAT-WP4684": "4eff6a8f0c6ff32463b5098c8987600615ac2ff7d8107a1271ef140d6226dcc0",
        }
        self.assertEqual({item["source_id"]: item["content_raw_sha256"] for item in sources}, expected)
        self.assertTrue(all(item["not_a_new_measurement"] for item in [self.data["provenance"]]))

    def test_sphere_records_match_report_model_dates_and_units(self):
        records = self.data["off_road"]["integrating_sphere"]["records"]
        self.assertEqual([row["report_model"] for row in records], ["45C04", "BF4-9", "BF3-A6"])
        self.assertEqual([row["test_date"] for row in records], ["2026-04-23", "2026-03-10", "2026-03-10"])
        self.assertEqual([row["luminous_flux_lm"] for row in records], [3047, 2875, 1428])
        self.assertEqual([row["power_w"] for row in records], [40.72, 48.15, 19.03])
        self.assertEqual([row["cct_k"] for row in records], [6201, 6185, 6543])
        for row in records:
            self.assertEqual((row["temperature_c"], row["relative_humidity_pct"]), (25.3, 65.0))

    def test_goniophotometer_keeps_method_conditions_and_display_boundaries(self):
        records = self.data["off_road"]["goniophotometer"]["records"]
        self.assertEqual([row["maximum_intensity_cd"] for row in records], [90887.52, 143601.83, 13289.78])
        self.assertEqual([row["road_plane_peak_lux"] for row in records], [170.9, 230.6, 99.75])
        self.assertEqual([row["power_w"] for row in records], [32.69, 47.58, 19.44])
        self.assertEqual([row["beam_map_display"]["length_m"] for row in records], [350.0, 520.0, 200.0])
        for row in records:
            self.assertEqual(row["mount_height_m"], 1.000)
            self.assertEqual(row["angular_scan"]["step_deg"], 5)
            self.assertEqual(row["beam_map_display"]["contours_lx"], [15, 5, 1])
        self.assertNotIn("luminous_efficacy_lm_per_w", DATA.read_text(encoding="utf-8"))

    def test_repeat_counts_and_scope_are_preserved(self):
        repeat = self.data["repeat_measurements"]
        scope = repeat["archive_scope"]
        self.assertEqual([scope[key] for key in ("integrating_sphere_reports_total", "white_light_reports", "colored_light_reports_excluded", "distinct_white_light_models", "selected_white_light_model_pairs", "selected_pairs_within_cct_rule")], [179, 165, 14, 147, 7, 3])
        self.assertEqual((scope["chamber_temperature_c"]["min"], scope["chamber_temperature_c"]["max"]), (25.0, 25.3))
        self.assertEqual((scope["supply_voltage_v"]["min"], scope["supply_voltage_v"]["max"]), (12.99, 13.20))
        summary = repeat["white_light_efficacy_summary_lm_per_w"]
        self.assertEqual([summary[key] for key in ("minimum", "median", "mean", "maximum", "standard_deviation", "coefficient_of_variation_pct")], [20.31, 55.57, 54.22, 87.66, 15.82, 29.17])
        self.assertIn("Not stated", summary["standard_deviation_basis"])

    def test_pair_values_keep_orientation_and_verdict_labels(self):
        repeat = self.data["repeat_measurements"]
        selected = repeat["selected_white_light_pairs"]
        self.assertEqual([row["report_model"] for row in selected], ["PY35-1-Spot", "PY4-7-Spot", "PY4-7-Flood"])
        self.assertEqual([row["published_efficacy_gap_pct"] for row in selected], [1.2, 2.3, 3.1])
        self.assertEqual([row["published_cct_difference_k"] for row in selected], [2, 3, 14])
        other = repeat["other_white_light_pairs"]
        self.assertEqual([row["report_model"] for row in other], ["M-T6-BS", "M-T4-BS", "M-T5-BS", "M-N-M3-T"])
        self.assertEqual([row["published_verdict"] for row in other], ["Observation", "Excluded", "Excluded", "Excluded"])
        self.assertEqual(repeat["non_white_pair"]["report_1"]["cct_k"], 3435)
        self.assertEqual(repeat["non_white_pair"]["published_efficacy_gap_pct"], 29.3)

    def test_excerpt_has_no_placeholder_or_zero_substituted_for_unreported_measurement(self):
        def walk(value, path):
            if isinstance(value, dict):
                for key, item in value.items():
                    walk(item, f"{path}.{key}")
            elif isinstance(value, list):
                self.assertTrue(value, f"empty list: {path}")
                for index, item in enumerate(value):
                    walk(item, f"{path}[{index}]")
            elif value is None:
                self.fail(f"null instead of an explicit scope statement or absent field: {path}")
            elif isinstance(value, str):
                self.assertTrue(value.strip(), f"empty text: {path}")
        walk(self.data, "dataset")


if __name__ == "__main__":
    unittest.main()

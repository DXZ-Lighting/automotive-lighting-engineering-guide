"""Fixed checks for the 2026-12-19 public light measurement dataset.

These are local repository tests over already-published values. They are not new
laboratory measurements, CI runs, or claims about search indexing.
"""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "public-light-measurements-2026-12-19"
DATASET_ID = "dxz-public-light-measurements-2026-12-19"
RAW_BASE = (
    "https://raw.githubusercontent.com/DXZ-Lighting/"
    "automotive-lighting-engineering-guide/main/data/public-light-measurements-2026-12-19/"
)
PUBLISHED_CURRENT_URL = (
    "https://raw.githubusercontent.com/DXZ-Lighting/"
    "automotive-lighting-engineering-guide/main/data/published-current.csv"
)
V11_BASE = (
    "https://raw.githubusercontent.com/DXZ-Lighting/"
    "automotive-lighting-engineering-guide/main/data/lab-reliability-and-thermal-2026-12-21/"
)
DB_PAGE_URL = "https://dxzchina.com/resources/led-light-measurement-database/"

HEADERS = {
    "products": [
        "model_id", "model_name", "product_type", "beam_pattern", "product_id",
        "product_url", "product_title_on_site", "url_http_status", "evidence_tier",
        "inclusion_status", "primary_source_id", "all_source_ids",
        "lab_record_count", "blog_record_count", "notes",
    ],
    "photometric_records": [
        "record_id", "source_id", "source_type", "source_url", "page_modified",
        "model_id", "method", "test_date", "evidence_tier", "evidence_strength",
        "role", "colour_mode", "supply_voltage_v", "current_a", "power_w",
        "power_basis", "luminous_flux_lm", "efficacy_lm_w", "cct_k",
        "peak_intensity_cd", "lux_at_10m", "lux_at_10m_basis",
        "ground_plane_peak_lux", "virtual_25m_screen_peak_lux",
        "one_lux_distance_m", "one_lux_distance_basis", "peak_lx_per_w",
        "catalog_theoretical_lumens_lm", "catalog_one_lux_distance_m", "notes",
        "conflict_note",
    ],
    "power_analyzer_records": [
        "record_id", "source_id", "source_url", "page_modified", "model_id",
        "test_date", "sample_count", "supply_voltage_v", "initial_power_w",
        "final_power_w", "drop_pct", "log_published", "evidence_strength", "notes",
    ],
    "beam_maps": [
        "record_id", "source_id", "source_url", "page_modified", "model_id",
        "road_plane_display_length_m", "display_width_m", "contours_shown_lux", "notes",
    ],
    "repeat_pairs": [
        "pair_id", "source_id", "source_url", "page_modified", "model_id",
        "population", "report_1_efficacy_lm_w", "report_2_efficacy_lm_w",
        "mean_efficacy_lm_w", "gap_pct", "cct_report_1_k", "cct_report_2_k",
        "cct_gap_k", "ra_report_1", "ra_report_2", "source_group_label",
        "classification", "notes",
    ],
    "archive_cct_groups": [
        "group_id", "source_id", "source_url", "page_modified", "group_label",
        "cct_values_k", "report_count", "cct_spread_k", "classification", "notes",
    ],
    "archive_statistics": [
        "statistic_id", "source_id", "source_url", "page_modified", "population",
        "metric", "unit", "n", "value", "sd", "cv_pct", "notes",
    ],
    "ansi_cct_reference": [
        "nominal_cct_k", "cct_reference_k", "tolerance_k", "duv_target",
        "duv_tolerance", "standard", "notes",
    ],
    "estimated_values": [
        "estimate_id", "source_id", "source_url", "page_modified", "model_id",
        "supply_voltage_v", "estimated_current_a", "estimate_basis",
        "value_status", "notes",
    ],
    "conflicts": [
        "conflict_id", "model_id", "metric", "value_primary", "source_primary",
        "value_secondary", "source_secondary", "severity", "resolution", "note",
    ],
}

FILES = {
    "products": "products.csv",
    "photometric_records": "photometric-records.csv",
    "power_analyzer_records": "power-analyzer-records.csv",
    "beam_maps": "beam-map-summary.csv",
    "repeat_pairs": "repeat-pairs.csv",
    "archive_cct_groups": "archive-cct-groups.csv",
    "archive_statistics": "archive-statistics.csv",
    "ansi_cct_reference": "ansi-cct-reference.csv",
    "estimated_values": "estimated-values.csv",
    "conflicts": "conflicts.csv",
}
EXPECTED_FILES = {
    "products.csv", "photometric-records.csv", "photometric-records-lab.csv",
    "photometric-records-blog.csv", "power-analyzer-records.csv",
    "beam-map-summary.csv", "repeat-pairs.csv", "archive-cct-groups.csv",
    "archive-statistics.csv", "ansi-cct-reference.csv", "estimated-values.csv",
    "conflicts.csv", "dxz-public-light-measurements.json",
    "dxz-public-light-measurements.schema.json", "dataset-schema.json",
    "dxz-public-light-measurements-jsonld.json", "README.md",
}
DIRTY_TOKENS = (
    "DXZ_MEASURED_TEST_2026_11", "DXZ_TEST_RECORD_BACKFILL_2026_11", "?scout=",
    "~", "WooCommerce", "WC ", "product 468", "product 1458", "5624", "3976",
    "Raw SKU",
)


def read_csv(name, header):
    with (DATA_DIR / name).open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == header, "%s header mismatch" % name
        return list(reader)


class PublicMeasurementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.master = json.loads((DATA_DIR / "dxz-public-light-measurements.json").read_text(encoding="utf-8"))
        cls.schema = json.loads((DATA_DIR / "dataset-schema.json").read_text(encoding="utf-8"))
        cls.jsonld = json.loads((DATA_DIR / "dxz-public-light-measurements-jsonld.json").read_text(encoding="utf-8"))
        cls.struct_schema = json.loads((DATA_DIR / "dxz-public-light-measurements.schema.json").read_text(encoding="utf-8"))
        cls.csv_tables = {key: read_csv(name, HEADERS[key]) for key, name in FILES.items()}

    # ------------------------------------------------------------ inventory
    def test_all_seventeen_files_are_present(self):
        names = {p.name for p in DATA_DIR.iterdir() if p.is_file()}
        self.assertEqual(names, EXPECTED_FILES)
        self.assertEqual(self.master["counts"]["files"], len(EXPECTED_FILES))

    def test_fixed_counts_match_dataset_and_master(self):
        expected = {
            "products": 55, "photometric_records": 54, "power_analyzer_records": 3,
            "beam_maps": 3, "repeat_pairs": 8, "archive_cct_groups": 11,
            "archive_statistics": 99, "ansi_cct_reference": 8,
            "estimated_values": 11, "conflicts": 13,
        }
        counts = self.master["counts"]
        self.assertEqual(counts["photometric_lab"], 20)
        self.assertEqual(counts["photometric_blog"], 34)
        self.assertEqual(counts["distinct_master_product_models"], 46)
        self.assertEqual(counts["measured_included_products"], 39)
        self.assertEqual(counts["weak_conditional_not_counted_strong"], 6)
        self.assertEqual(counts["archive_only"], 8)
        self.assertEqual(counts["lab_report_model_only"], 1)
        self.assertEqual(counts["excluded_variant_not_identifiable"], 1)
        for key, count in expected.items():
            self.assertEqual(len(self.csv_tables[key]), count, key)
            self.assertEqual(counts[key], count, key)
            self.assertEqual(len(self.master["tables"][key]), count, key)

    def test_csv_header_order_and_unique_ids(self):
        id_col = {
            "products": "model_id", "photometric_records": "record_id",
            "power_analyzer_records": "record_id", "beam_maps": "record_id",
            "repeat_pairs": "pair_id", "archive_cct_groups": "group_id",
            "archive_statistics": "statistic_id", "conflicts": "conflict_id",
            "estimated_values": "estimate_id",
        }
        for key, col in id_col.items():
            values = [row[col] for row in self.csv_tables[key]]
            self.assertEqual(len(values), len(set(values)), key)

    def test_photometric_split_reproduces_master_and_distinct_models(self):
        phot = self.csv_tables["photometric_records"]
        lab = read_csv("photometric-records-lab.csv", HEADERS["photometric_records"])
        blog = read_csv("photometric-records-blog.csv", HEADERS["photometric_records"])
        self.assertEqual(phot, lab + blog)
        self.assertEqual({r["source_type"] for r in lab}, {"dxz_lab_results_page"})
        self.assertEqual({r["source_type"] for r in blog}, {"dxz_blog_table"})
        self.assertEqual(len({r["model_id"] for r in phot}), 46)

    def test_inclusion_status_partition(self):
        statuses = {}
        for row in self.csv_tables["products"]:
            statuses[row["inclusion_status"]] = statuses.get(row["inclusion_status"], 0) + 1
        self.assertEqual(statuses, {
            "measured_included": 39,
            "archive_only": 8,
            "weak_conditional_not_counted_strong": 6,
            "lab_report_model_only": 1,
            "excluded_variant_not_identifiable": 1,
        })
        phot_models = {r["model_id"] for r in self.csv_tables["photometric_records"]}
        for row in self.csv_tables["products"]:
            if row["inclusion_status"] == "measured_included":
                self.assertIn(row["model_id"], phot_models)

    # --------------------------------------------------------- round trips
    def test_csv_values_match_master_cells(self):
        def cell(value):
            if value is None:
                return ""
            if isinstance(value, bool):
                return "true" if value else "false"
            return str(value)

        for key, header in HEADERS.items():
            for csv_row, master_row in zip(self.csv_tables[key], self.master["tables"][key]):
                self.assertEqual(
                    [cell(csv_row.get(col)) for col in header],
                    [cell(master_row.get(col)) for col in header],
                    key,
                )

    def test_schema_and_jsonld_are_consistent(self):
        self.assertEqual(self.jsonld, {"@context": "https://schema.org", "@graph": [self.schema]})
        self.assertEqual(self.schema["@type"], "Dataset")
        self.assertEqual(self.schema["url"], DB_PAGE_URL)
        self.assertEqual(self.schema["license"], "https://creativecommons.org/licenses/by/4.0/")
        self.assertTrue(self.schema["isAccessibleForFree"])
        self.assertEqual(len(self.schema["distribution"]), 22)
        for item in self.schema["distribution"]:
            url = item["contentUrl"]
            self.assertTrue(
                url.startswith(RAW_BASE) or url == PUBLISHED_CURRENT_URL or url.startswith(V11_BASE),
                url,
            )
            self.assertNotIn("?", url)
        mirror_schema = ROOT / "data" / "dxz-public-light-measurements-2026-12-19" / "dataset-schema.json"
        self.assertEqual((DATA_DIR / "dataset-schema.json").read_bytes(), mirror_schema.read_bytes())

    def test_structural_schema_requires_expected_keys(self):
        self.assertEqual(self.struct_schema["$schema"], "http://json-schema.org/draft-07/schema#")
        for key in ("schema_version", "dataset_id", "title", "version", "counts", "tables", "sources"):
            self.assertIn(key, self.struct_schema["required"])
        self.assertEqual(self.master["schema_version"], "1.0.0")
        self.assertEqual(self.master["prepared_on"], "2026-12-19")
        self.assertEqual(self.master["dataset_id"], DATASET_ID)
        for key in HEADERS:
            self.assertIn(key, self.master["field_descriptions"])
            self.assertEqual(set(self.master["field_descriptions"][key]), set(HEADERS[key]))

    # ------------------------------------------------------------ semantics
    def test_archive_band_sums(self):
        rows = self.csv_tables["archive_statistics"]
        bands = [int(r["value"]) for r in rows if r["metric"].startswith("reports_gohd_band_")]
        self.assertEqual(len(bands), 6)
        self.assertEqual(sum(bands), 100)
        ra_groups = {
            r["metric"]: int(r["value"]) for r in rows
            if r["metric"] in (
                "reports_ra_group_lt_65", "reports_ra_group_65_to_70",
                "reports_ra_group_70_to_75", "reports_ra_group_ge_75",
            )
        }
        self.assertEqual(ra_groups, {
            "reports_ra_group_lt_65": 10,
            "reports_ra_group_65_to_70": 41,
            "reports_ra_group_70_to_75": 83,
            "reports_ra_group_ge_75": 31,
        })
        self.assertEqual(sum(ra_groups.values()), 165)

    def test_estimates_are_never_measured(self):
        for row in self.csv_tables["estimated_values"]:
            self.assertEqual(row["value_status"], "source_estimated")
            self.assertIn("estimate", row["estimate_basis"].lower())
        for row in self.csv_tables["power_analyzer_records"]:
            self.assertEqual(row["log_published"], "false")

    def test_ansi_reference_is_historical_and_target_centered(self):
        for row in self.csv_tables["ansi_cct_reference"]:
            self.assertIn("C78.377-2008", row["standard"])
            self.assertIn("historical reference", row["standard"])
            self.assertIn("not a full chromaticity-quadrangle", row["notes"])
            self.assertIn("6000 K", row["notes"])

    def test_derived_bases_are_labelled(self):
        phot = self.csv_tables["photometric_records"]
        self.assertTrue(any(r["lux_at_10m_basis"].startswith("source_derived") for r in phot))
        self.assertTrue(any(r["one_lux_distance_basis"].startswith("printed (sqrt") for r in phot))
        self.assertTrue(any(r["one_lux_distance_basis"].startswith("source_derived") for r in phot))
        self.assertTrue(any(r["power_basis"] == "not_reported" for r in phot))
        self.assertFalse(any(r["power_basis"] == "nominal" for r in phot))
        hf5 = next(r for r in self.csv_tables["products"] if r["model_id"] == "H-F-5C")
        self.assertNotIn("?", hf5["beam_pattern"])

    def test_readme_states_the_published_figures(self):
        readme = (DATA_DIR / "README.md").read_text(encoding="utf-8")
        for text in ("55", "46", "54", "39", "13", "No per-SKU measured 24 V", "CC BY 4.0"):
            self.assertIn(text, readme)

    # -------------------------------------------------------------- hygiene
    def test_no_internal_build_tokens_in_published_files(self):
        for path in sorted(DATA_DIR.iterdir()):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            for token in DIRTY_TOKENS:
                self.assertNotIn(token, text, "%s contains %r" % (path.name, token))

    def test_no_internal_ids_in_schema_or_jsonld(self):
        for path in (DATA_DIR / "dataset-schema.json", DATA_DIR / "dxz-public-light-measurements-jsonld.json"):
            text = path.read_text(encoding="utf-8")
            for token in ("?scout=", "wp-json", "build\\", "build/", "3976", "5624", "product 468"):
                self.assertNotIn(token, text, "%s contains %r" % (path.name, token))
            self.assertNotIn("?", text)

    def test_source_registry_uses_public_urls(self):
        self.assertEqual(len(self.master["sources"]), 18)
        self.assertEqual(len(self.master["laboratory_pages"]), 6)
        for source in self.master["sources"]:
            self.assertTrue(source["url"].startswith("https://dxzchina.com/"), source["url"])
            self.assertEqual(source["accessed"], "2026-12-19")
            self.assertRegex(source["page_modified"], r"^2026-\d{2}-\d{2}T")
        for page in self.master["laboratory_pages"]:
            self.assertTrue(page["url"].startswith("https://dxzchina.com/dxz-laboratory/research-library/"))
        for row in self.csv_tables["products"]:
            if row["product_url"]:
                self.assertTrue(row["product_url"].startswith("https://dxzchina.com/products/"))
                self.assertEqual(row["url_http_status"], "200")


if __name__ == "__main__":
    unittest.main()

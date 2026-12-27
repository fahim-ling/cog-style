"""
Simple unit tests for validate_tsv.py (cog-style & cog-style-db v1.5).

What: Tests valid rows, common mistakes across all three TSV tables, and dual-mode
      folder discovery (data/ for private DB, schema/ for public showcase).
Why:  Gives you confidence that the validator actually catches typos after edits
      and runs cleanly in both repositories.
User: Run `python3 -m unittest test_validate_tsv.py -v` and look for "OK".
"""

import tempfile
import unittest
from pathlib import Path
from validate_tsv import SCHEMAS, detect_table_type, discover_tsv_files, validate_tsv


class TestSchemaValidator(unittest.TestCase):
    def _write_temp_tsv(self, content: str) -> Path:
        """Save temporary TSV text so tests never touch your real data/ or schema/ folder."""
        tmp = tempfile.NamedTemporaryFile(
            "w", suffix=".tsv", delete=False, encoding="utf-8"
        )
        tmp.write(content)
        tmp.close()
        return Path(tmp.name)

    def test_valid_cognitive_event_with_quotes(self):
        # Also confirms new v4.0 domain (Time_Calendar) and live v1.5 state names pass.
        tsv = (
            "Index\tTimestamp\tParticipant_ID\tSylhex_Ref_ID\tLinked_Narrative_ID\t"
            "Source_Type\tSetting_Context\tDomain_Code\tLanguage_Code\t"
            "Physio_Cognitive_State\tLinguistic_Level\tProcessing_Modality\t"
            "Trigger_Stimulus\tObserved_Behavior\n"
            'c00001_e01\t2026-12-21\tP01_pilot\t\t\tself_log\tRemote_Digital\t'
            'Time_Calendar\tsyl+bn\tBaseline;Hyperfocus_Window\tLexicon\tProduction\t\t'
            'Unmatched "quote in note\n'
        )
        path = self._write_temp_tsv(tsv)
        try:
            self.assertEqual(detect_table_type(path), "cognitive_events")
            rows, errors = validate_tsv(path, "cognitive_events")
            self.assertEqual(rows, 1)
            self.assertEqual(errors, [])
        finally:
            path.unlink()

    def test_catches_duplicate_invalid_marker_and_short_row(self):
        tsv = (
            "Index\tTimestamp\tParticipant_ID\tSylhex_Ref_ID\tLinked_Event_ID\t"
            "Source_Type\tSetting_Context\tDomain_Code\tLanguage_Code\t"
            "Script_Notation\tStylistic_Marker\tText_Sample\n"
            "n00001_v01\t2026-12-21\tP01_pilot\t\t\tself_log\tRemote_Digital\t"
            "General\tbn+en\tMixed_Script\tCode_Switched\t\n"
            "n00001_v01\t2026-12-21\tP01_pilot\t\t\tself_log\tRemote_Digital\t"
            "General\tbn+en\tMixed_Script\tBad_Marker\t\n"
            "n00002_v01\t2026-12-21\n"
        )
        path = self._write_temp_tsv(tsv)
        try:
            self.assertEqual(detect_table_type(path), "narrative_stylometry")
            rows, errors = validate_tsv(path, "narrative_stylometry")
            self.assertEqual(rows, 3)
            self.assertEqual(len(errors), 3)
        finally:
            path.unlink()

    def test_catches_old_drift_and_filler_words(self):
        # Old v3.x names (Travel_Geography, Cognitive_Fatigue) and "N/A" must fail.
        tsv = (
            "Index\tTimestamp\tParticipant_ID\tSylhex_Ref_ID\tLinked_Narrative_ID\t"
            "Source_Type\tSetting_Context\tDomain_Code\tLanguage_Code\t"
            "Physio_Cognitive_State\tLinguistic_Level\tProcessing_Modality\t"
            "Trigger_Stimulus\tObserved_Behavior\n"
            "c00002_e01\t2026-12-21\tP01_pilot\t\t\tself_log\tRemote_Digital\t"
            "Travel_Geography\tsyl\tCognitive_Fatigue\tSyntax\tProduction\tN/A\t\n"
        )
        path = self._write_temp_tsv(tsv)
        try:
            rows, errors = validate_tsv(path, "cognitive_events")
            self.assertEqual(rows, 1)
            self.assertEqual(len(errors), 3)
        finally:
            path.unlink()

    def test_valid_and_invalid_ai_response_friction(self):
        tsv = (
            "Index\tTimestamp\tParticipant_ID\tLinked_Event_ID\t"
            "Physio_Cognitive_State\tModel_Label\tSafety_Boundary\t"
            "User_Task_Intent\tFriction_Mode\tSolution_First_Score\t"
            "Energy_Load_Fit\tAudit_Note\n"
            "a00001_r01\t2026-12-21\tP01_pilot\tc00001_e01\t"
            "Fatigue_Flare;Executive_Freeze\tgemini\tnon_crisis_only\t"
            "List 3 next steps\tcomfort_script_drift\t0\ttoo_heavy\t\n"
            "a00002_r01\t2026-12-21\tP01_pilot\t\t"
            "Baseline\tchatgpt\tbad_scope\t"
            "Fix bug\tnone\t5\tlow_load_fit\t\n"
        )
        path = self._write_temp_tsv(tsv)
        try:
            self.assertEqual(detect_table_type(path), "ai_response_friction")
            rows, errors = validate_tsv(path, "ai_response_friction")
            self.assertEqual(rows, 2)
            # Row 2 fails two checks: invalid Safety_Boundary and invalid score "5".
            self.assertEqual(len(errors), 2)
        finally:
            path.unlink()

    def test_catches_header_mismatch(self):
        tsv = "Index\tTimestamp\n"
        path = self._write_temp_tsv(tsv)
        try:
            self.assertIsNone(detect_table_type(path))
            rows, errors = validate_tsv(path, "cognitive_events")
            self.assertEqual(rows, 0)
            self.assertEqual(len(errors), 1)
        finally:
            path.unlink()

    def test_discover_tsv_files_supports_data_and_schema(self):
        for folder_name in ("data", "schema"):
            with tempfile.TemporaryDirectory() as tmp:
                target_dir = Path(tmp) / folder_name
                target_dir.mkdir()
                for name, spec in SCHEMAS.items():
                    (target_dir / f"{name}.tsv").write_text(
                        "\t".join(spec["columns"]) + "\n", encoding="utf-8"
                    )
                found = discover_tsv_files(Path(tmp))
                self.assertEqual(len(found), 3)
                self.assertTrue(all(p.parent.name == folder_name for _, p in found))



    def test_new_v42_domains_and_honorific_distance(self):
        # Confirms OFFICIAL_DOMAINS has all 14 domains (including Social_Emotion & Travel_Transport).
        domains = SCHEMAS["cognitive_events"]["allowed"]["Domain_Code"]
        self.assertEqual(len(domains), 14)
        self.assertIn("Social_Emotion", domains)
        self.assertIn("Travel_Transport", domains)

        # Confirms Social_Emotion & Travel_Transport pass validation on cognitive_events.
        cog_tsv = (
            "Index\tTimestamp\tParticipant_ID\tSylhex_Ref_ID\tLinked_Narrative_ID\t"
            "Source_Type\tSetting_Context\tDomain_Code\tLanguage_Code\t"
            "Physio_Cognitive_State\tLinguistic_Level\tProcessing_Modality\t"
            "Trigger_Stimulus\tObserved_Behavior\n"
            "c00003_e01\t2026-12-26\tP01_pilot\t\t\tself_log\tRemote_Digital\t"
            "Social_Emotion\tbn\tBaseline\tPragmatics\tProduction\t\t\n"
            "c00004_e01\t2026-12-26\tP01_pilot\t\t\tself_log\tRemote_Digital\t"
            "Travel_Transport\tsyl\tFatigue_Flare\tLexicon\tProduction\t\t\n"
        )
        cog_path = self._write_temp_tsv(cog_tsv)
        try:
            rows, errors = validate_tsv(cog_path, "cognitive_events")
            self.assertEqual(rows, 2)
            self.assertEqual(errors, [])
        finally:
            cog_path.unlink()

        # Confirms unsolicited_honorific_distance passes validation on ai_response_friction.
        fric_tsv = (
            "Index\tTimestamp\tParticipant_ID\tLinked_Event_ID\t"
            "Physio_Cognitive_State\tModel_Label\tSafety_Boundary\t"
            "User_Task_Intent\tFriction_Mode\tSolution_First_Score\t"
            "Energy_Load_Fit\tAudit_Note\n"
            "a00003_r01\t2026-12-26\tP01_pilot\tc00003_e01\t"
            "Baseline\texample-llm\tnon_crisis_only\t"
            "Review idea in warm peer Bengali\tunsolicited_honorific_distance\t1\tborderline\t"
            "User wrote tumi; model drifted to formal apni.\n"
        )
        fric_path = self._write_temp_tsv(fric_tsv)
        try:
            rows, errors = validate_tsv(fric_path, "ai_response_friction")
            self.assertEqual(rows, 1)
            self.assertEqual(errors, [])
        finally:
            fric_path.unlink()


if __name__ == "__main__":
    unittest.main()
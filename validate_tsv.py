"""
Dual-mode schema validator for cog-style & cog-style-db (v1.5, CogStyle Lab).

What: Checks the three UTF-8 TSV tables inside data/ (private SSOT) or schema/
      (public showcase) for exact headers, required fields, duplicate Index IDs,
      filler tokens, and allowed values.
Why:  Lets the exact same script run cleanly in both repos — validating working rows
      in private cog-style-db and open header templates in public cog-style.
User: Prints a short "Passed" line for each clean table, or lists the exact
      line number and column name to fix.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

# Shared 14 official domains from SYLHEX Research (schemaRelease.ts v4.2).
# Fixed old v3.x value "Travel_Geography" -> "Time_Calendar"; added Social_Emotion & Travel_Transport.
OFFICIAL_DOMAINS = {
    "General", "Daily_Life", "Time_Calendar", "Food_Hospitality",
    "Nature_Environment", "Culture_Folklore", "Religion_Spirituality",
    "Health_Medicine", "Commerce_Economy", "Education_Science",
    "Governance_Law", "Technology_Media", "Social_Emotion",
    "Travel_Transport",
}

SETTING_CONTEXTS = {
    "Intl_Study_Work", "Intl_Daily_Social", "Home_Family_Kin",
    "Home_Community_Work_Edu", "Remote_Digital", "Other",
}

LANGUAGE_CODES = {
    "syl", "bn", "en", "ru", "syl+bn", "syl+en", "syl+ru",
    "bn+en", "bn+ru", "en+ru", "multilingual",
}

SOURCE_TYPES = {"self_log", "reddit", "discord", "other"}

# Shared 7 physio-cognitive states (exact live names from CogStyle Lab).
# Reused by both cognitive_events and ai_response_friction so names never drift.
PHYSIO_COGNITIVE_STATES = {
    "Baseline", "Fatigue_Flare", "Illness_Flare", "Post_Exertion_Crash",
    "Hyperfocus_Window", "Sensory_Overload", "Executive_Freeze",
}

# Blank cells should stay empty (""); block common placeholder words.
FORBIDDEN_FILLERS = {"null", "n/a", "nan", "undefined"}

SCHEMAS: dict[str, dict] = {
    # Table A: 14 columns (v1.4 unchanged)
    "cognitive_events": {
        "columns": [
            "Index", "Timestamp", "Participant_ID", "Sylhex_Ref_ID",
            "Linked_Narrative_ID", "Source_Type", "Setting_Context",
            "Domain_Code", "Language_Code", "Physio_Cognitive_State",
            "Linguistic_Level", "Processing_Modality", "Trigger_Stimulus",
            "Observed_Behavior",
        ],
        "required": [
            "Index", "Setting_Context", "Language_Code",
            "Physio_Cognitive_State", "Linguistic_Level", "Processing_Modality",
        ],
        "allowed": {
            "Source_Type": SOURCE_TYPES,
            "Setting_Context": SETTING_CONTEXTS,
            "Domain_Code": OFFICIAL_DOMAINS,
            "Language_Code": LANGUAGE_CODES,
            "Physio_Cognitive_State": PHYSIO_COGNITIVE_STATES,
            "Linguistic_Level": {
                "Phonology_Tone", "Morphology", "Syntax", "Lexicon",
                "Pragmatics", "Orthography_Script", "Multimodal",
            },
            "Processing_Modality": {
                "Comprehension", "Production", "Translation_Switching",
                "Metalinguistic", "Mixed",
            },
        },
        "multi_value": {"Physio_Cognitive_State", "Linguistic_Level"},
    },
    # Table B: 12 columns (v1.4 unchanged)
    "narrative_stylometry": {
        "columns": [
            "Index", "Timestamp", "Participant_ID", "Sylhex_Ref_ID",
            "Linked_Event_ID", "Source_Type", "Setting_Context",
            "Domain_Code", "Language_Code", "Script_Notation",
            "Stylistic_Marker", "Text_Sample",
        ],
        "required": [
            "Index", "Setting_Context", "Language_Code", "Stylistic_Marker",
        ],
        "allowed": {
            "Source_Type": SOURCE_TYPES,
            "Setting_Context": SETTING_CONTEXTS,
            "Domain_Code": OFFICIAL_DOMAINS,
            "Language_Code": LANGUAGE_CODES,
            "Script_Notation": {
                "Syloti_Nagri", "Bangla_Script", "Scientific_Roman",
                "Latin_Standard", "Cyrillic", "IPA", "Mixed_Script",
            },
            "Stylistic_Marker": {
                "Direct_Literal", "Fragmented_Flow", "Structured_Analytical",
                "Code_Switched", "Standard_Fluid", "Other",
            },
        },
        "multi_value": set(),
    },
    # Table C: 12 columns (NEW in v1.5 — Human-Energy-Aware AI friction audit)
    "ai_response_friction": {
        "columns": [
            "Index", "Timestamp", "Participant_ID", "Linked_Event_ID",
            "Physio_Cognitive_State", "Model_Label", "Safety_Boundary",
            "User_Task_Intent", "Friction_Mode", "Solution_First_Score",
            "Energy_Load_Fit", "Audit_Note",
        ],
        "required": [
            "Index", "Physio_Cognitive_State", "Model_Label",
            "Safety_Boundary", "User_Task_Intent", "Friction_Mode",
            "Solution_First_Score", "Energy_Load_Fit",
        ],
        "allowed": {
            "Physio_Cognitive_State": PHYSIO_COGNITIVE_STATES,
            "Safety_Boundary": {"non_crisis_only", "excluded_crisis"},
            "Friction_Mode": {
                "none", "cognitive_overload", "comfort_script_drift",
                "false_positive_deflection", "verbosity_drift",
                "tone_patronizing", "unsolicited_honorific_distance", "mixed",
            },
            "Solution_First_Score": {"0", "1", "2"},
            "Energy_Load_Fit": {"low_load_fit", "borderline", "too_heavy"},
        },
        "multi_value": {"Physio_Cognitive_State"},
    },
}


def detect_table_type(file_path: Path) -> str | None:
    """Match a TSV file's first line against one of the three v1.5 table headers."""
    with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        header = next(reader, [])
    for table_type, schema in SCHEMAS.items():
        if header == schema["columns"]:
            return table_type
    return None


def validate_tsv(file_path: Path, table_type: str) -> tuple[int, list[str]]:
    """Check one TSV file and return (row_count, list_of_error_messages)."""
    if table_type not in SCHEMAS:
        raise ValueError(f"Unknown table type: {table_type}")

    schema = SCHEMAS[table_type]
    errors: list[str] = []
    seen_ids: set[str] = set()
    total_rows = 0

    with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        if reader.fieldnames != schema["columns"]:
            errors.append(f"Header mismatch. Expected {len(schema['columns'])} columns.")
            return total_rows, errors

        for line_num, row in enumerate(reader, start=2):
            total_rows += 1

            # Catch extra or missing tab columns before reading cell values.
            if None in row or any(v is None for v in row.values()):
                errors.append(f"Line {line_num}: column count mismatch (check extra/missing tabs)")
                continue

            # Reject common filler words so missing values stay strictly blank.
            for col, val in row.items():
                if val.strip().lower() in FORBIDDEN_FILLERS:
                    errors.append(
                        f"Line {line_num}: filler word '{val.strip()}' in '{col}' (leave cell blank)"
                    )

            # Check required columns are not empty.
            for col in schema["required"]:
                if not row[col].strip():
                    errors.append(f"Line {line_num}: missing required field '{col}'")

            # Keep every Index ID unique inside the file.
            row_id = row["Index"].strip()
            if row_id:
                if row_id in seen_ids:
                    errors.append(f"Line {line_num}: duplicate Index '{row_id}'")
                seen_ids.add(row_id)

            # Check closed-set dropdown values (supports Primary;Secondary when listed).
            for col, allowed_values in schema["allowed"].items():
                raw_val = row[col].strip()
                if not raw_val:
                    continue
                parts = raw_val.split(";") if col in schema["multi_value"] else [raw_val]
                for part in parts:
                    token = part.strip()
                    if not token:
                        errors.append(f"Line {line_num}: empty value segment in '{col}'")
                    elif token not in allowed_values:
                        errors.append(f"Line {line_num}: invalid '{token}' in '{col}'")

    return total_rows, errors


def discover_tsv_files(base_dir: Path) -> list[tuple[str, Path]]:
    """
    Auto-detect repository layout:
      - Private SSOT (cog-style-db): checks data/
      - Public showcase (cog-style): checks schema/
    """
    for folder_name in ("data", "schema"):
        target_dir = base_dir / folder_name
        if not target_dir.is_dir():
            continue
        targets: list[tuple[str, Path]] = []
        for tsv_file in sorted(target_dir.glob("*.tsv")):
            detected = detect_table_type(tsv_file)
            if detected:
                targets.append((detected, tsv_file))
        if targets:
            return targets
    return []


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate v1.5 cog-style / cog-style-db TSV files inside data/ or schema/."
    )
    parser.add_argument(
        "table_type",
        nargs="?",
        choices=sorted(SCHEMAS.keys()),
        help="Optional table name (auto-detected when omitted).",
    )
    parser.add_argument(
        "file_path",
        nargs="?",
        type=Path,
        help="Optional path to a .tsv file.",
    )
    args = parser.parse_args()

    if bool(args.table_type) != bool(args.file_path):
        parser.error("Provide both <table_type> and <file_path>, or omit both to check data/ or schema/.")

    if args.table_type and args.file_path:
        if not args.file_path.is_file():
            print(f"Error: file not found -> {args.file_path}")
            return 1
        targets = [(args.table_type, args.file_path)]
    else:
        targets = discover_tsv_files(Path(__file__).resolve().parent)

    if not targets:
        print("No matching v1.5 TSV files found in 'data/' or 'schema/'. Nothing to validate yet.")
        return 0

    has_errors = False
    for table_name, path in targets:
        rows, issues = validate_tsv(path, table_name)
        print(f"Checked {rows} rows in {path.parent.name}/{path.name} ({table_name})")
        if issues:
            has_errors = True
            for issue in issues:
                print(" -", issue)
        else:
            print(" -> Passed v1.5 schema validation.")

    return 1 if has_errors else 0


if __name__ == "__main__":
    sys.exit(main())

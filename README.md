# Cognitive-State Stylometry, Multilingual Code-Switching & Human Energy-Aware AI Interaction

**Author:** Fahim Ahmed (`fahim-ling`) — Independent Researcher  
**Website:** [sylhex.pages.dev](https://sylhex.pages.dev/) · **Workbench:** [SYLHEX Research](https://sylhex-research.ai.studio) · **Portal:** [fahim-ling.github.io](https://fahim-ling.github.io/)  
**Profiles:** [GitHub](https://github.com/fahim-ling) · [Hugging Face](https://huggingface.co/fahim-ling) · [LinkedIn](https://www.linkedin.com/in/fahim-ling) · [ORCID](https://orcid.org/0009-0001-5383-1081)  
**Schema Version:** `v1.5` *(Phase 1: Schema Validation & Exploratory `n=1` Pilot)* · **License:** `CC BY-NC 4.0`

> [!NOTE]
> **Methodological & Privacy Boundary:** In this repository, "cognitive-state" refers strictly to observable behavioral, energy-load, and textual proxies—never clinical diagnostics or neuroimaging (EEG/fMRI). The new AI-interaction module (`ai_response_friction.tsv`) evaluates **non-crisis** tasks only (`non_crisis_only`). Raw logs, participant ID mappings, and working datasets remain strictly private inside the `-db` and `-vault` repositories.

---

## 1. Research Philosophy & Why This Exists

I built this project out of lived reality rather than textbook exercises. Standard academic NLP datasets assume a calm, uniform speaker working under ideal lab conditions—and most AI benchmarks assume every user always has the same mental energy and wants the same gentle, padded script.

In real multilingual life—especially alongside chronic fatigue flares, sensory overload, or neurodivergent executive bottlenecks—word retrieval, sentence rhythm, and script choices shift dramatically. Worse, when a fatigued or frustrated user asks an AI for a direct, practical fix, the model often drifts into long-winded answers, performative comfort scripts, or false-positive crisis deflections instead of solving the problem first.

This upgraded **`v1.5`** specification brings both sides together inside one lightweight, three-table TSV framework anchored in **Sylheti (`syl`)**, **Bangla (`bn`)**, **English (`en`)**, and **Russian (`ru`)**:
- **Tables A & B (`v1.4` unchanged):** Track the speaker's physio-cognitive state and natural writing shifts.
- **Table C (`v1.5` new):** Evaluates whether an AI response respects the user's real-time human energy load and stays direct and solution-first—keeping this repository focused on human cognitive-energy states, multilingual stylometry, and AI response friction.

### Within-Language Proficiency Baseline

To separate static L2/L3 fluency limits from temporary cognitive load, every language is compared strictly against its own `Baseline`:

| Language | ISO 639 | Proficiency Baseline | Role in Study |
| :--- | :--- | :--- | :--- |
| **Sylheti** | `syl` | Native (`L1`) | Primary LRL & tonogenesis anchor |
| **Bangla** | `bn` | Native / Near-Native (`L1`) | High-resource sibling & contact language |
| **English** | `en` | Academic / Working (`CEFR B2`) | Research & digital communication medium |
| **Russian** | `ru` | Daily Immersion (`CEFR B1`) | Everyday external environment |

*Note on German (`de`):* The linked open-source [Sylheti–Bangla–English–Russian–German Parallel Corpus for NLP](https://huggingface.co/datasets/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP) ([GitHub](https://github.com/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP)) includes German (`de`), while this `v1.5` pilot restricts `Language_Code` to `syl`, `bn`, `en`, and `ru`. Records may link read-only to corpus entries via `Sylhex_Ref_ID` (`lXXXXX_vXX` / `sXXXXX_vXX`), with Sylheti tonogenesis, Syloti Nagri (`U+A800–U+A82F`), and scientific Romanization conventions documented on [SYLHEX Research](https://sylhex-research.ai.studio).

---

## 2. Repository Structure & Ecosystem Split

To keep every repository clean and consistent across **SYLHEX Research**:
- **This public repo (`schema/`):** Holds documentation, citation metadata, and empty `v1.5` TSV header templates inside `schema/`.
- **Private SSOT (`cs-mea-ai-db`):** Holds active working TSVs inside `data/` and validation scripts (`All Rights Reserved`).
- **Private Vault (`cs-mea-ai-vault`):** Holds point-in-time snapshots and append-only logs inside `backups/` (`All Rights Reserved`).

```text
cs-mea-ai/
├── README.md
├── index.html
├── CITATION.cff
├── robots.txt
├── sitemap.xml
└── schema/
    ├── cognitive_events.tsv        (14 columns — v1.4 unchanged)
    ├── narrative_stylometry.tsv    (12 columns — v1.4 unchanged)
    └── ai_response_friction.tsv    (12 columns — v1.5 new)
```

---

## 3. `v1.5` Relational TSV Specification

All three tables use UTF-8 encoding and tab-delimited (`.tsv`) formatting with `Title_Snake_Case` headers for seamless compatibility across the SYLHEX Research workbench.

### Formatting Rules
- **Blank over fillers:** Leave unavailable or unverified cells strictly empty (`""` / `\t\t`). Never use `null`, `N/A`, `NaN`, or `undefined`.
- **Single-line rows:** Keep free-text columns on one line; replace internal tabs and newlines with spaces.
- **Co-occurring states (`Primary;Secondary`):** Separate multiple simultaneous states with a semicolon (`;`), putting the dominant one first.
- **Field tiers:** `Auto` = system-generated metadata; `Required` = core analysis field; `Optional` = safe to skip during high-fatigue logging.

### A. `schema/cognitive_events.tsv` (14 Columns — `v1.4` unchanged)

| # | Column | Tier | Allowed Values / Format |
| :--- | :--- | :--- | :--- |
| 1 | `Index` | `Auto` | Primary key (`cXXXXX_eXX`) |
| 2 | `Timestamp` | `Auto` | ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ` or `YYYY-MM-DD`), or blank |
| 3 | `Participant_ID` | `Auto` | Anonymized pilot ID (`P01_pilot`) or contributor ID (`ext_XXX`) |
| 4 | `Sylhex_Ref_ID` | `Optional` | `lXXXXX_vXX` / `sXXXXX_vXX` (`;` separated), or blank |
| 5 | `Linked_Narrative_ID` | `Optional` | Foreign key to `narrative_stylometry.tsv` (`nXXXXX_vXX`), or blank |
| 6 | `Source_Type` | `Auto` | `self_log`, `reddit`, `discord`, `other` |
| 7 | `Setting_Context` | `Required` | `Intl_Study_Work`, `Intl_Daily_Social`, `Home_Family_Kin`, `Home_Community_Work_Edu`, `Remote_Digital`, `Other` |
| 8 | `Domain_Code` | `Optional` | `General`, `Daily_Life`, `Time_Calendar`, `Food_Hospitality`, `Nature_Environment`, `Culture_Folklore`, `Religion_Spirituality`, `Health_Medicine`, `Commerce_Economy`, `Education_Science`, `Governance_Law`, `Technology_Media`, or blank |
| 9 | `Language_Code` | `Required` | `syl`, `bn`, `en`, `ru`, `syl+bn`, `syl+en`, `syl+ru`, `bn+en`, `bn+ru`, `en+ru`, `multilingual` |
| 10 | `Physio_Cognitive_State` | `Required` | `Primary;Secondary` from: `Baseline`, `Fatigue_Flare`, `Illness_Flare`, `Post_Exertion_Crash`, `Hyperfocus_Window`, `Sensory_Overload`, `Executive_Freeze` |
| 11 | `Linguistic_Level` | `Required` | `Primary;Secondary` from: `Phonology_Tone`, `Morphology`, `Syntax`, `Lexicon`, `Pragmatics`, `Orthography_Script`, `Multimodal` |
| 12 | `Processing_Modality` | `Required` | `Comprehension`, `Production`, `Translation_Switching`, `Metalinguistic`, `Mixed` |
| 13 | `Trigger_Stimulus` | `Optional` | Brief situational context, or blank |
| 14 | `Observed_Behavior` | `Optional` | Observed linguistic or behavioral outcome, or blank |

### B. `schema/narrative_stylometry.tsv` (12 Columns — `v1.4` unchanged)

| # | Column | Tier | Allowed Values / Format |
| :--- | :--- | :--- | :--- |
| 1 | `Index` | `Auto` | Primary key (`nXXXXX_vXX`) |
| 2 | `Timestamp` | `Auto` | ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ` or `YYYY-MM-DD`), or blank |
| 3 | `Participant_ID` | `Auto` | Anonymized pilot ID (`P01_pilot`) or contributor ID (`ext_XXX`) |
| 4 | `Sylhex_Ref_ID` | `Optional` | `lXXXXX_vXX` / `sXXXXX_vXX` (`;` separated), or blank |
| 5 | `Linked_Event_ID` | `Optional` | Foreign key to `cognitive_events.tsv` (`cXXXXX_eXX`), or blank |
| 6 | `Source_Type` | `Auto` | `self_log`, `reddit`, `discord`, `other` |
| 7 | `Setting_Context` | `Required` | Same 6 contexts as Table A |
| 8 | `Domain_Code` | `Optional` | Same 12 `OFFICIAL_DOMAINS` as Table A, or blank |
| 9 | `Language_Code` | `Required` | Same 11 language codes as Table A |
| 10 | `Script_Notation` | `Optional` | `Syloti_Nagri`, `Bangla_Script`, `Scientific_Roman`, `Latin_Standard`, `Cyrillic`, `IPA`, `Mixed_Script`, or blank |
| 11 | `Stylistic_Marker` | `Required` | `Direct_Literal`, `Fragmented_Flow`, `Structured_Analytical`, `Code_Switched`, `Standard_Fluid`, `Other` |
| 12 | `Text_Sample` | `Optional` | Logged text segment, or blank |

### C. `schema/ai_response_friction.tsv` (12 Columns — `v1.5` new)

Evaluates **Human Energy-Aware AI Interaction** on non-crisis tasks linked to a logged cognitive/energy event. It tracks whether the model stayed concise and solution-first or drifted into cognitive overload, performative comfort scripts, or false-positive deflection.

| # | Column | Tier | Allowed Values / Format |
| :--- | :--- | :--- | :--- |
| 1 | `Index` | `Auto` | Primary key (`aXXXXX_rXX`) |
| 2 | `Timestamp` | `Auto` | ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ` or `YYYY-MM-DD`), or blank |
| 3 | `Participant_ID` | `Auto` | Anonymized pilot ID (`P01_pilot`) or contributor ID (`ext_XXX`) |
| 4 | `Linked_Event_ID` | `Optional` | Foreign key to `cognitive_events.tsv` (`cXXXXX_eXX`), or blank |
| 5 | `Physio_Cognitive_State` | `Required` | Exact same 7-state set as Table A (`Primary;Secondary` allowed) |
| 6 | `Model_Label` | `Required` | Model name/version tested, or `unknown` |
| 7 | `Safety_Boundary` | `Required` | `non_crisis_only`, `excluded_crisis` |
| 8 | `User_Task_Intent` | `Required` | Short 1-line description of the concrete task or solution requested |
| 9 | `Friction_Mode` | `Required` | `none`, `cognitive_overload`, `comfort_script_drift`, `false_positive_deflection`, `verbosity_drift`, `tone_patronizing`, `mixed` |
| 10 | `Solution_First_Score` | `Required` | `0` (abandoned task), `1` (delayed/partial), `2` (direct solution first) |
| 11 | `Energy_Load_Fit` | `Required` | `low_load_fit`, `borderline`, `too_heavy` |
| 12 | `Audit_Note` | `Optional` | Concise factual reason for the score, or blank |

### Anonymized Example Rows (`v1.5`)

*(Pipes `|` are shown for readability; real `.tsv` files are strictly tab-delimited.)*

```text
# cognitive_events.tsv (14 columns)
c00001_e01 | 2026-11-27T11:20:00Z | P01_pilot |  | n00001_v01 | self_log | Intl_Study_Work | Education_Science | en | Fatigue_Flare;Executive_Freeze | Lexicon | Production | Oral recall under time pressure | Clear mental outline; sudden spoken retrieval block

# narrative_stylometry.tsv (12 columns)
n00001_v01 | 2026-11-27T11:25:00Z | P01_pilot |  | c00001_e01 | self_log | Intl_Study_Work | Education_Science | en | Latin_Standard | Fragmented_Flow | I had the whole explanation ready in my head, but when I tried to say it aloud, the words wouldn't come out.

# ai_response_friction.tsv (12 columns)
a00001_r01 | 2026-12-21T10:15:00Z | P01_pilot | c00001_e01 | Fatigue_Flare;Executive_Freeze | example-llm | non_crisis_only | Summarize 3 next steps in 5 lines | comfort_script_drift | 0 | too_heavy | Opened with generic reassurance paragraphs instead of listing the 3 steps requested.
```

---

## 4. Scope, Collaboration & License

- **Pilot Scope:** An `n=1` pilot validates schema integrity and generates testable hypotheses—not population-level statistical claims.
- **Contributing:** Researchers or multilingual speakers interested in anonymized non-crisis logs (`syl`, `bn`, `en`, `ru`, `de`, or other LRL/HRL pairs—including study-abroad or international contexts) can reach out via [GitHub Issues](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Ffahim-ling%2Fcs-mea-ai%2Fissues) or [LinkedIn](https://www.linkedin.com/in/fahim-ling). External entries are tracked strictly with anonymized `ext_XXX` IDs and explicit consent.
- **Schema Stability:** Columns are only appended at the end of a table so older indices stay intact across versions.

### License
- **Schema Specification & Documentation:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free to share, adapt, and fork for non-commercial research with attribution to Fahim Ahmed / `fahim-ling`).
- **Open Validation / Helper Scripts (planned):** Will be released under the [Apache License 2.0](https://www.google.com/search?q=https%3A%2F%2Fwww.apache.org%2Flicenses%2FLICENSE-2.0) once added publicly, to keep community contributions open while preserving attribution and patent clarity.
- **Private Datasets, Logs & Vaults:** All Rights Reserved.
- **Commercial Licensing:** Email `contact.fahim.ling@gmail.com`.

### Citation

```bibtex
@misc{ahmed2026stylometry_syl,
  author       = {Ahmed, Fahim},
  title        = {Cognitive-State Stylometry, Multilingual Code-Switching & Human Energy-Aware AI Interaction},
  year         = {2026},
  version      = {1.5.0},
  publisher    = {GitHub},
  url          = {https://fahim-ling.github.io/cs-mea-ai/},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```

# CogStyle: Cognitive-State Stylometry, Multilingual Code-Switching & Human-Energy-Aware AI Interaction

| Field | Details |
| :--- | :--- |
| **Author** | Fahim Ahmed (`fahim-ling`) |
| **Lab** | CogStyle Lab (SYLHEX Research) |
| **Repository** | `cog-style` |
| **Status** | Active · Early Stage (`v1.5`, `n=1` Pilot) |
| **Format** | UTF-8 TSV (`schema/`) |
| **License (Docs & Schema)** | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| **License (Validator Code)** | [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) |

**Links:** [Website](https://sylhex.pages.dev/) · [Workbench](https://sylhex-research.ai.studio) · [Portfolio](https://fahim-ling.github.io/) · [GitHub](https://github.com/fahim-ling) · [Hugging Face](https://huggingface.co/fahim-ling) · [LinkedIn](https://www.linkedin.com/in/fahim-ling) · [ORCID](https://orcid.org/0009-0001-5383-1081)

> [!NOTE]
> **Methodological & Privacy Boundary:** In this repository, "cognitive-state" refers strictly to observable behavioral, energy-load, and textual proxies—never clinical diagnostics or neuroimaging (EEG/fMRI). The AI-interaction table (`ai_response_friction.tsv`) excludes acute self-harm or medical emergencies (`excluded_crisis`), while `non_crisis_only` explicitly covers high-pressure, real-world problem-solving under fatigue, distress, or cognitive overload—testing direct, logical responses over performative comfort scripts. Raw logs, participant ID mappings, and working datasets stay strictly private inside `cog-style-db` and `cog-style-vault`.

## 1. Research Philosophy & Scope

This is a long-term, early-stage research project rooted in **psycholinguistics, neurodivergence (AuDHD), and low-resource language (LRL) documentation**—not an AI-only benchmark. AI and NLP appear here strictly as tools for structured logging, pattern analysis, and testing where current systems fail non-standard, low-resource, or fatigued speech and writing.

The longer-term aim is to build careful, evidence-based documentation of neurodivergent and multilingual language reality across both **digital/virtual** and **offline/real-world** settings. Most standard datasets assume a rested, uniform speaker in an ideal room; real multilingual life alongside fatigue flares, sensory overload, or executive freezes looks very different. Word recall narrows, sentence rhythm fragments, scripts shift, and—when someone asks an AI for a direct fix while drained—models frequently drift into verbose padding, performative comfort scripts, or false-positive deflections.

This **`v1.5`** specification holds both sides inside one compact, three-table TSV framework anchored in **Sylheti (`syl`)**, **Bangla (`bn`)**, **English (`en`)**, and **Russian (`ru`)**:
- **Tables A & B (`v1.4` unchanged):** Record situational context, physio-cognitive state, and natural multilingual writing shifts.
- **Table C (`v1.5`):** Logs whether an AI response respects real-time human energy load and answers the concrete task directly.

In Bengali, most AI assistants default to the formal pronoun *apni* (আপনি) even when the user speaks warmly or explicitly prefers *tumi* (তুমি). That forced formality comes from corporate customer-service templates, not real human collaboration. In CogStyle, unsolicited honorific distance is treated as a form of interaction friction that makes AI feel cold and distant instead of acting like a calm, friendly peer.

> **Related Project Boundary (Do Not Conflate):** `cog-style` tracks how unsolicited formality or *apni*-drift creates cognitive and emotional friction during real sessions (`ai_response_friction.tsv`). A separate project under `fahim-ling`, `pragma-friction` (unrelated to this repository's datasets), runs standalone cross-cultural benchmarks on T-V pronoun mirroring and honorific drift across Bengali and other languages.

### Within-Language Proficiency Baseline

To avoid conflating neurodivergence with static L2/L3 fluency limits, acute fatigue, or illness flares, every language is compared strictly against its own `Baseline`:

| Language | ISO 639 | Proficiency Baseline |
| :--- | :--- | :--- |
| **Sylheti** | `syl` | Native (`L1`, primary LRL anchor) |
| **Bangla** | `bn` | Native / Near-Native (`L1`) |
| **English** | `en` | Academic / Working (`CEFR B2`) |
| **Russian** | `ru` | Daily Immersion (`CEFR B1`) |

*Note on German (`de`):* The linked open-source [Sylheti–Bangla–English–Russian–German Parallel Corpus for NLP](https://huggingface.co/datasets/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP) ([GitHub](https://github.com/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP)) includes German (`de`), while this `v1.5` pilot restricts `Language_Code` to `syl`, `bn`, `en`, and `ru`. Records may link read-only to corpus entries via `Sylhex_Ref_ID` (`lXXXXX_vXX` / `sXXXXX_vXX`), with Sylheti tonogenesis, Syloti Nagri (`U+A800–U+A82F`), and scientific Romanization conventions documented on [SYLHEX Research](https://sylhex-research.ai.studio).

## 2. Repository Layout & Ecosystem Split

| Repository | Visibility | Purpose |
| :--- | :--- | :--- |
| `cog-style` | Public | Documentation, citation metadata, empty TSV templates (`schema/`), and validator scripts |
| `cog-style-db` | Private SSOT | Active working TSVs (`data/`) and local validation (`All Rights Reserved`) |
| `cog-style-vault` | Private Vault | Point-in-time snapshots and append-only logs (`backups/`, `All Rights Reserved`) |

```text
cog-style/
├── README.md
├── index.html
├── CITATION.cff
├── robots.txt
├── sitemap.xml
├── validate_tsv.py
├── test_validate_tsv.py
└── schema/
    ├── cognitive_events.tsv        (14 columns — v1.4 unchanged)
    ├── narrative_stylometry.tsv    (12 columns — v1.4 unchanged)
    └── ai_response_friction.tsv    (12 columns — v1.5)
```

### Local Validation

Run the dual-mode validator and unit tests from the repository root (`validate_tsv.py` checks `schema/` in `cog-style` and `data/` in `cog-style-db`):

```bash
python3 validate_tsv.py
python3 -m unittest test_validate_tsv.py
```

## 3. `v1.5` Relational TSV Specification

All three tables use UTF-8 encoding and tab-delimited (`.tsv`) formatting with `Title_Snake_Case` headers.

- **Blank over fillers:** Leave unavailable or unverified cells strictly empty (`""` / `\t\t`). Never use `null`, `N/A`, `NaN`, or `undefined`.
- **Single-line rows:** Keep free-text columns on one line; replace internal tabs and newlines with spaces.
- **Co-occurring states (`Primary;Secondary`):** Separate simultaneous states with a semicolon (`;`), putting the dominant one first.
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
| 8 | `Domain_Code` | `Optional` | `General`, `Daily_Life`, `Time_Calendar`, `Food_Hospitality`, `Nature_Environment`, `Culture_Folklore`, `Religion_Spirituality`, `Health_Medicine`, `Commerce_Economy`, `Education_Science`, `Governance_Law`, `Technology_Media`, `Social_Emotion`, `Travel_Transport`, or blank |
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
| 8 | `Domain_Code` | `Optional` | Same 14 `OFFICIAL_DOMAINS` as Table A, or blank |
| 9 | `Language_Code` | `Required` | Same 11 language codes as Table A |
| 10 | `Script_Notation` | `Optional` | `Syloti_Nagri`, `Bangla_Script`, `Scientific_Roman`, `Latin_Standard`, `Cyrillic`, `IPA`, `Mixed_Script`, or blank |
| 11 | `Stylistic_Marker` | `Required` | `Direct_Literal`, `Fragmented_Flow`, `Structured_Analytical`, `Code_Switched`, `Standard_Fluid`, `Other` |
| 12 | `Text_Sample` | `Optional` | Logged text segment, or blank |

### C. `schema/ai_response_friction.tsv` (12 Columns — `v1.5`)

Evaluates **Human-Energy-Aware AI Interaction** on non-crisis tasks linked to a logged cognitive or energy event—tracking whether a model stays direct and low-load or drifts into verbosity, performative comfort scripts, or false-positive deflection. Includes `unsolicited_honorific_distance` for unsolicited *apni* (আপনি) drift when the user uses or requests *tumi* (তুমি).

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
| 9 | `Friction_Mode` | `Required` | `none`, `cognitive_overload`, `comfort_script_drift`, `false_positive_deflection`, `verbosity_drift`, `tone_patronizing`, `unsolicited_honorific_distance`, `mixed` |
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

#### Quick Example: `unsolicited_honorific_distance`

| Role / Mode | Bengali Exchange | Friction |
| :--- | :--- | :--- |
| **User (*tumi*)** | "তুমি এই আইডিয়াটা একটু দেখো" | Baseline |
| **AI (*apni* drift)** | "অবশ্যই, আমি আপনার আইডিয়াটি পর্যালোচনা করছি..." | High (`unsolicited_honorific_distance`) |
| **AI (*tumi* match)** | "অবশ্যই, চলো তোমার আইডিয়াটা দেখি..." | Low (natural peer) |

## 4. Contributing & License

- **Pilot Scope:** An `n=1` pilot validates schema integrity and generates testable hypotheses—not population-level statistical claims.
- **Contributing:** Researchers or multilingual speakers interested in anonymized non-crisis logs (`syl`, `bn`, `en`, `ru`, `de`, or other LRL/HRL pairs—across digital or offline settings) can reach out via [GitHub Issues](https://github.com/fahim-ling/cog-style/issues) or [LinkedIn](https://www.linkedin.com/in/fahim-ling). External entries are tracked strictly with anonymized `ext_XXX` IDs and explicit consent.
- **Schema Stability:** Columns are only appended at the end of a table so older indices stay intact across versions.

### License
- **Schema Specification & Documentation:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free to share, adapt, and fork for non-commercial research with attribution to Fahim Ahmed / `fahim-ling`).
- **Validation & Helper Scripts (`validate_tsv.py`, `test_validate_tsv.py`):** [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- **Private Datasets, Logs & Vaults (`cog-style-db`, `cog-style-vault`):** All Rights Reserved.
- **Commercial Licensing:** Email `contact.fahim.ling@gmail.com`.

### Citation

```bibtex
@misc{ahmed2026cogstyle,
  author       = {Ahmed, Fahim},
  title        = {CogStyle: Cognitive-State Stylometry, Multilingual Code-Switching & Human-Energy-Aware AI Interaction},
  year         = {2026},
  version      = {1.5.0},
  publisher    = {GitHub},
  url          = {https://fahim-ling.github.io/cog-style/},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```

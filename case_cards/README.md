# case_cards

Eight fictional outpatient cases adapted to Egyptian practice. Each case has two files:

- `sNN_<name>.md`: the **patient brief** (Arabic, for the patient actor) and the **doctor brief** (English, for the doctor). Print them separately; each actor sees only their own part.
- `sNN_fields.json`: the **reference structured fields** for the case: diagnoses (with ICD-10), medications (Egyptian brand + generic), allergies, vitals, investigations, follow-up, and the English terms expected in the conversation.

| ID | Case | Allergy to capture | Number of medications |
| --- | --- | --- | --- |
| s01 | [Hypertension follow-up, uncontrolled after stopping medication](s01_hypertension.md) | None known | 2 |
| s02 | [Type 2 diabetes follow-up, poor control with neuropathy](s02_diabetes.md) | Septrin (co-trimoxazole) | 5 |
| s03 | [Acute gastroenteritis after street food](s03_gastroenteritis.md) | Flagyl (metronidazole) | 4 |
| s04 | [Acute tonsillitis in a patient allergic to penicillin](s04_tonsillitis.md) | Augmentin (penicillin) | 2 |
| s05 | [Acute uncomplicated cystitis](s05_cystitis.md) | None known | 2 |
| s06 | [Dyspepsia with positive H. pylori and NSAID use](s06_dyspepsia_hpylori.md) | None known | 6 |
| s07 | [Asthma, mild exacerbation, not on a controller](s07_asthma.md) | aspirin | 3 |
| s08 | [Acute mechanical low back pain after lifting](s08_low_back_pain.md) | None known | 2 |

## How the cards are used

1. A participating Egyptian doctor reviews all 8 cards and confirms brands, doses and plans (requirement R4). Freeze them before the first recording.
2. Each pair (doctor + patient actor) records every case once: 8 cases x 3 pairs = 24 recordings.
3. The patient actor improvises from the patient brief; the doctor follows the doctor brief but speaks naturally. Nobody reads a script.
4. After each recording, the coordinator copies `sNN_fields.json` to `fields/eg_sNN_pX.json` and removes anything that was **not actually said** in that recording (checked against the transcript). Berta can only be scored on what it heard.
5. IRYCIS uses the same 8 cards to record the Spanish versions.

## Field schema (`sNN_fields.json`)

| Key | Type | Example |
| --- | --- | --- |
| `case_id` | string | `"s01"` |
| `diagnoses` | list of `{text, icd10}` | `{"text": "Essential hypertension, uncontrolled", "icd10": "I10"}` |
| `medications` | list of `{brand, generic, dose, route, frequency, duration, status}` | status is one of `new`, `continued`, `restarted`, `dose_changed`, `stopped` |
| `allergies` | list of `{substance, brand, reaction}` | `{"substance": "penicillin", "brand": "Augmentin", "reaction": "lip swelling and hives"}` |
| `allergy_status` | string | `"no known drug allergies"` or `"allergy recorded"` |
| `vitals` | object of numbers | `bp_systolic`, `bp_diastolic`, `heart_rate`, `temp_c`, `spo2`, `respiratory_rate`, `weight_kg`, ... |
| `investigations` | list of strings | `"lipid profile"` |
| `follow_up` | string | `"2 weeks"` |
| `english_terms` | list of strings | terms used for the English-term error rate |

ICD-10 codes follow the WHO ICD-10. Brand names are common Egyptian market brands; the reviewing doctor should replace any that are not typical in their clinic.

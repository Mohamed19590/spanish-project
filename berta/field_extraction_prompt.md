# Field extraction prompt

Berta generates notes but no structured fields. Add this as a custom note type in Berta (or send it to the same LLM with the transcript) to obtain fields that `scripts/evaluate_fields.py` can score. Keep the prompt identical across all runs.

```text
You are given the transcript of an outpatient consultation in Egyptian Arabic with English medical terms.
Extract ONLY information that was actually said. Do not infer anything that was not stated.
Return valid JSON and nothing else, with exactly these keys:

{
  "diagnoses":   [{"text": "<diagnosis in English>", "icd10": "<WHO ICD-10 code or empty string>"}],
  "medications": [{"brand": "<brand name as said, or empty>", "generic": "<generic name, or empty>",
                   "dose": "<e.g. 5 mg>", "route": "<oral/inhaled/topical/...>",
                   "frequency": "<e.g. once daily>", "duration": "<e.g. 5 days or long-term>",
                   "status": "<new|continued|restarted|dose_changed|stopped>"}],
  "allergies":   [{"substance": "<substance>", "brand": "<brand if said>", "reaction": "<reaction if said>"}],
  "allergy_status": "<'no known drug allergies' or 'allergy recorded' or 'not discussed'>",
  "vitals": {"bp_systolic": <number>, "bp_diastolic": <number>, "heart_rate": <number>, "temp_c": <number>,
             "spo2": <number>, "respiratory_rate": <number>, "weight_kg": <number>},
  "investigations": ["<test ordered or reported>"],
  "follow_up": "<when, if said>"
}

Leave out any vital sign that was not said. Use English for all values.
```

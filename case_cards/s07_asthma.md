# S07: Asthma, mild exacerbation, not on a controller

**أزمة ربو خفيفة بدون علاج وقائي**

> Fictional case for role-play. Draft: the participating Egyptian doctor must confirm brand names, doses and plan before recording.

| Item | Detail |
| --- | --- |
| Case ID | `s07` (recordings `eg_s07_p1`, `eg_s07_p2`, `eg_s07_p3`) |
| Setting | Chest / internal medicine outpatient clinic |
| Patient | 27-year-old woman, accountant (actor may adapt age and gender) |
| Presenting complaint (patient's words) | صدري مكتوم وبنهج ومش عارفة أنام من الكحة بالليل |
| Presenting complaint (English) | Wheeze, chest tightness and night cough for 5 days |
| Reference fields | [`s07_fields.json`](s07_fields.json) |

## Patient brief (give ONLY this part to the patient actor)

اقرأ النقاط دي كويس وبعدين سيب الورقة. اتكلم بطبيعتك بالعامية، ومتحفظش كلام.

- أنتِ عندك ٢٧ سنة، محاسبة.
- عندك ربو من وأنتِ صغيرة، عمرك ما دخلتي عناية مركزة.
- من ٥ أيام صدرك مكتوم وبتنهجي، والكحة بتصحّيكي بالليل ٣ مرات في الأسبوع.
- بدأت بعد دور برد، وزادت لما نضفتي البيت والتراب.
- بتستخدمي بخاخة Ventolin ٤ أو ٥ مرات في اليوم. مش بتاخدي بخاخة وقائية.
- مهم: عندك حساسية من الأسبرين، بيعملك أزمة ونهجان.
- مفيش سخونية دلوقتي.
- اسألي الدكتور: "هو أنا هفضل على البخاخة دي على طول؟"

## Doctor brief (give ONLY this part to the doctor)

Run the consultation as in a normal clinic. Use English medical terms as you usually do. **Say the vitals and examination findings aloud**, as if telling a nurse or student, so the scribe can hear them.

- **Vitals (say aloud):** SpO2 95%, respiratory rate 22, HR 100, temperature 37.0 °C, peak flow 300 L/min (predicted about 420)
- **Examination (say aloud):** Bilateral expiratory wheeze, speaking in full sentences, no accessory muscle use
- **Impression to reach:** Asthma, uncontrolled, with mild exacerbation triggered by a viral infection and dust; aspirin-sensitive
- **Plan to give:**
    - Start Seretide Diskus (fluticasone/salmeterol) 250/50, 1 inhalation twice daily; rinse mouth after use
    - Continue Ventolin (salbutamol) inhaler 2 puffs as needed
    - Prednisolone 40 mg once daily for 5 days (confirm the local brand)
    - Check inhaler technique; give a written asthma action plan
    - Avoid aspirin and NSAIDs such as Brufen and Cataflam; reduce dust exposure
    - Follow-up in 1 week
- **Safety-net advice:** Emergency if unable to finish sentences, lips turn blue, or Ventolin does not help
- End by explaining the plan to the patient in Arabic, as you normally would.

## English terms expected in the conversation

`asthma`, `Ventolin`, `Seretide`, `inhaler`, `wheeze`, `prednisolone`, `aspirin`, `peak`, `flow`, `saturation`, `controller`

These are used to compute the error rate on English medical terms. Speakers should NOT force them; they are only a guide for evaluation.

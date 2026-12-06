# S01: Hypertension follow-up, uncontrolled after stopping medication

**متابعة ضغط مرتفع غير منتظم بعد إيقاف العلاج**

> Fictional case for role-play. Draft: the participating Egyptian doctor must confirm brand names, doses and plan before recording.

| Item | Detail |
| --- | --- |
| Case ID | `s01` (recordings `eg_s01_p1`, `eg_s01_p2`, `eg_s01_p3`) |
| Setting | Internal medicine outpatient clinic, follow-up visit |
| Patient | 52-year-old man, accountant (actor may adapt age and gender) |
| Presenting complaint (patient's words) | الضغط عالي معايا الأيام دي وعندي صداع ورا راسي الصبح |
| Presenting complaint (English) | Morning headaches and high home BP readings for 3 weeks |
| Reference fields | [`s01_fields.json`](s01_fields.json) |

## Patient brief (give ONLY this part to the patient actor)

اقرأ النقاط دي كويس وبعدين سيب الورقة. اتكلم بطبيعتك بالعامية، ومتحفظش كلام.

- أنت راجل عندك ٥٢ سنة، بتشتغل محاسب.
- جاي متابعة ضغط. عندك ضغط من ٤ سنين.
- من ٣ أسابيع عندك صداع ورا راسك الصبح.
- قست الضغط في البيت وكان حوالي ١٦٠ على ١٠٠.
- وقفت دوا الضغط (Concor) من حوالي ١٠ أيام لأنه خلص ومشتريتهوش.
- مفيش وجع في صدرك، ولا زغللة في عينك، ولا ضعف في إيدك أو رجلك.
- بتدخن علبة سجاير في اليوم، وبتحب الأكل المملح، ومش بتتمشى.
- والدك جاتله جلطة في المخ وهو عنده ٦٥ سنة.
- معندكش حساسية من أي دوا.
- اسأل الدكتور في الآخر: "هو أنا لازم آخد الدوا ده على طول؟"

## Doctor brief (give ONLY this part to the doctor)

Run the consultation as in a normal clinic. Use English medical terms as you usually do. **Say the vitals and examination findings aloud**, as if telling a nurse or student, so the scribe can hear them.

- **Vitals (say aloud):** BP 165/100, HR 88, weight 92 kg
- **Examination (say aloud):** Heart sounds normal, chest clear, no lower-limb oedema
- **Impression to reach:** Uncontrolled essential hypertension due to stopping medication (non-adherence)
- **Plan to give:**
    - Restart Concor (bisoprolol) 5 mg once daily
    - Add Norvasc (amlodipine) 5 mg once daily
    - Low-salt diet, stop smoking, walk 30 minutes daily
    - Home BP log twice daily
    - Labs: serum creatinine, potassium, lipid profile, fasting blood sugar; ECG
    - Follow-up in 2 weeks with the BP log and results
- **Safety-net advice:** Come back urgently with chest pain, severe headache, weakness or blurred vision
- End by explaining the plan to the patient in Arabic, as you normally would.

## English terms expected in the conversation

`BP`, `Concor`, `Norvasc`, `ECG`, `lipid`, `profile`, `creatinine`, `potassium`, `compliance`, `follow-up`, `salt`

These are used to compute the error rate on English medical terms. Speakers should NOT force them; they are only a guide for evaluation.

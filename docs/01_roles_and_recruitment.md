# 01. Roles and recruitment

The Egyptian side needs 9 people plus a coordinator: 3 doctors, 3 patient actors, 1 transcriber (2 if possible) and 2 note raters. Use role codes everywhere in the repository; names and phone numbers stay off GitHub.

## Roles

| Code | Role | How many | Must have | Time needed |
| --- | --- | --- | --- | --- |
| C1 | Coordinator | 1 | Organises sessions, data, transfer, contact with IRYCIS | Throughout |
| D1-D3 | Doctor (role-play) | 3 | Practising Egyptian doctor; speaks as in real clinic with natural English terms | 2 half-days + 8 reference notes (~10 min each) |
| P1-P3 | Patient actor | 3 | Colleague, nurse or student; ordinary Egyptian Arabic, no medical jargon | 2 half-days |
| A1 | Transcriber | 1 | Fluent Egyptian Arabic, knows English medical terms, careful; installs Praat | 15-30 hours |
| A2 | Transcript checker (optional) | 1 | Same profile as A1 | 3-6 hours (checks 2-4 transcripts) |
| R1-R2 | Note rater | 2 | Doctors who did NOT act in the cases they rate | 4-8 hours each |

## Pairs and schedule

Each pair is fixed and records all 8 cases, so the 24 recordings are `eg_s01_p1` ... `eg_s08_p3`.

| Pair | Doctor | Patient actor | Session 1 (cases) | Session 2 (cases) |
| --- | --- | --- | --- | --- |
| p1 | D1 | P1 | s01-s04 | s05-s08 |
| p2 | D2 | P2 | s05-s08 | s01-s04 |
| p3 | D3 | P3 | s01-s04 | s05-s08 |

Pair p2 starts with the second half so that case order does not line up with fatigue or learning effects.

## Good mix to aim for

- At least one doctor who code-switches heavily and one who uses more Arabic.
- Both genders among doctors and among patient actors, if possible.
- Different specialties (internal medicine, family medicine, a surgical or ENT background).

## Invitation message (Arabic, for WhatsApp or email)

> السلام عليكم د. [الاسم]،
>
> بنحضّر اختبار صغير بالتعاون مع مستشفى رامون إي كاخال في مدريد، لتجربة برنامج ذكاء اصطناعي مفتوح المصدر بيكتب التقرير الطبي من كلام الدكتور والمريض بالعامية المصرية.
>
> المطلوب: تمثيل ٨ كشوف قصيرة (من ٥ لـ ١٠ دقايق لكل كشف) مع زميل بيمثل دور المريض، على حالات خيالية جاهزة. مفيش أي مرضى حقيقيين.
>
> الوقت: نص يوم مرتين تقريباً خلال [التواريخ]، وكتابة تقرير قصير لكل حالة بعد التسجيل.
>
> التسجيل بالموبايل، وبيتبعت بشكل مشفّر لفريق مدريد بعد موافقتك الكتابية.
>
> لو حضرتك مهتم، أبعتلك التفاصيل؟

## Confirmation checklist per person

- [ ] Agreed to take part
- [ ] Consent form (actors) or confidentiality statement (transcriber, raters) signed; ID recorded in `metadata/team_roster.csv`
- [ ] Sessions booked
- [ ] Briefing done (actors: `case_cards/README.md`; transcriber: `docs/03`; raters: `docs/06`)

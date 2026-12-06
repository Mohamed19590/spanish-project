# Requirements for the Egyptian side

The Egyptian side must deliver seven things before the 24 recordings can be run through Berta in Madrid. Each requirement below lists who owns it, which file in this repository supports it, and how to know it is done.

**Target:** all seven ready by **24 Dec 2026**, recordings done by **14 Jan 2027**, data package delivered to IRYCIS by **24 Jan 2027**, before Ramadan (expected about 8 Feb 2027).

## Summary

| # | Requirement | Owner | Supporting files | Done when |
| --- | --- | --- | --- | --- |
| R1 | 3 doctors and 3 people to act as patients | Coordinator | `metadata/team_roster.csv`, `docs/01_roles_and_recruitment.md` | 6 people confirmed, consent signed, 2 half-day slots booked per pair |
| R2 | 1 bilingual person to type the transcripts (15–30 h) | Coordinator | `docs/03_transcription_guideline.md`, `examples/*.TextGrid` | Annotator confirmed, trained on the demo file, Praat installed |
| R3 | 2 doctors to score the notes (not the actors) | Coordinator | `human_eval_data/`, `docs/06_note_rating_guideline.md` | 2 raters confirmed, calibrated on 1 demo note |
| R4 | 8 cases adapted to Egypt, with Egyptian brand names | Participating doctor + coordinator | `case_cards/` | A doctor has reviewed all 8 cards and signed off brands, doses and plans |
| R5 | Signed consent forms from everyone recorded | Coordinator | `consent/consent_form_ar_en.md` | Form approved by the institution; 6 signed forms filed in Egypt; IDs in `metadata/` |
| R6 | Institutional approval to send audio to Spain | Coordinator + institution | `docs/05_institutional_approval_request.md` | Written reply from ethics committee and legal/data-protection contact |
| R7 | A phone to record and a secure way to send files | Coordinator + IRYCIS | `docs/02_recording_protocol.md`, `docs/04_data_transfer_protocol.md` | Test recording made; encrypted test transfer received and checksum confirmed by IRYCIS |

## R1. Three doctors and three patient actors

- [ ] Recruit 3 practising Egyptian doctors (D1, D2, D3). They must speak as they really do in clinic, with natural English medical terms.
- [ ] Recruit 3 patient actors (P1, P2, P3): colleagues, nurses or students who speak ordinary Egyptian Arabic, not medical English.
- [ ] Form 3 fixed pairs: p1 = D1 + P1, p2 = D2 + P2, p3 = D3 + P3. Each pair records all 8 cases (24 recordings).
- [ ] Mix genders and ages where possible; try to include at least one doctor who code-switches heavily and one who uses more Arabic.
- [ ] Book 2 half-day sessions per pair (4 cases per session, 5–10 minutes each plus set-up).
- [ ] Each doctor also writes the reference note for each of their own 8 cases on the same day (about 10 minutes per note).

## R2. One bilingual transcriber

- [ ] Fluent Egyptian Arabic, knows English medical terms, careful and consistent.
- [ ] Workload: 2–4 hours of audio at roughly 6–8 hours of work per audio hour, so **15–30 hours**.
- [ ] Installs Praat (free) and transcribes the demo in `examples/` before starting.
- [ ] Optional but recommended: a second person checks 2–4 of the 24 transcripts (10–20%).

## R3. Two note raters

- [ ] Two doctors who did **not** act in the cases they rate. Simplest: two doctors outside D1–D3.
- [ ] They score Berta's notes blind, with the modified PDQI-9, and list incorrect statements and omissions.
- [ ] Workload: 24 notes each, or 48 if Madrid also runs the stronger-Arabic-model variant; roughly 4–8 hours each.

## R4. Eight Egyptian cases

- [ ] Review the 8 drafts in `case_cards/` with one participating doctor.
- [ ] Confirm the Egyptian brand names, doses and plans reflect normal local practice.
- [ ] Confirm the vitals and allergies are **said aloud** in each case. A scribe cannot capture what is never spoken.
- [ ] Freeze the cards (no edits after the first recording) and send them to IRYCIS for the Spanish versions.

## R5. Signed consent forms

- [ ] Send `consent/consent_form_ar_en.md` to the institution's ethics committee and legal contact for approval.
- [ ] Every person whose voice is recorded (6 actors) signs before recording. Annotator and raters sign a short confidentiality statement.
- [ ] Give each form an ID (`CN-001` …) and record only the ID in `metadata/metadata.csv`.
- [ ] Keep signed forms in Egypt. **Never commit them to Git.**

## R6. Institutional approval for transfer to Spain

- [ ] Send the request in `docs/05_institutional_approval_request.md` to the ethics committee and to the legal or data-protection contact.
- [ ] Ask two questions: does role-played recording need ethics review or is it exempt; and what is required to transfer the audio to IRYCIS in Spain under Egypt's Personal Data Protection Law (No. 151 of 2020) and its Executive Regulations (2025).
- [ ] Keep the written replies. Share a copy with IRYCIS.
- [ ] Fallback if transfer is not allowed in time: run Berta in Egypt and send only transcripts and scores.

## R7. Recording device and secure transfer

- [ ] One smartphone or tablet with enough storage; do-not-disturb mode on; tested recorder app.
- [ ] Optional: one extra phone per speaker for clean reference audio.
- [ ] Agree the transfer channel with IRYCIS (institutional SFTP or secure share), plus AES-256 encrypted archives and SHA-256 checksums.
- [ ] Do one test recording and one test transfer before the real sessions.

## Before recording starts: decisions to agree with IRYCIS

See [docs/08_decisions_to_agree_with_madrid.md](docs/08_decisions_to_agree_with_madrid.md). The most urgent decision: Berta's default speech model (Parakeet) is English-only, so the run must use WhisperX (Whisper large-v3) with an agreed language setting.

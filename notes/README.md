# notes

Reference notes written by the doctor who played each case, on the same day, in English and in their usual clinical shorthand. One JSON per recording, using PriMock57's fields plus project IDs:

| Field | Content |
| --- | --- |
| `recording_id` | e.g. `eg_s01_p1` |
| `case_id` | e.g. `s01` |
| `pair_id` | e.g. `p1` |
| `day`, `consultation` | Session number and order within the session (PriMock57 fields) |
| `presenting_complaint` | In the patient's words |
| `note` | The full note: history, examination, impression, plan |
| `highlights` | Key terms the doctor marks as most important (optional) |
| `written_by` | Role code, e.g. `D1` |
| `written_on` | Date, `YYYY-MM-DD` |

See `examples/eg_s00_demo_note.json`.

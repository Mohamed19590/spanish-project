# 04. Data transfer protocol

Audio leaves Egypt only as an AES-256 encrypted archive, through a channel agreed with IRYCIS, with checksums confirmed on arrival. It is never sent by email or messaging apps and never committed to Git.

## What goes in a batch

```
KATIB_EG_batch01/
  audio/          eg_sNN_pX.wav (16 kHz mono)
  transcripts/    eg_sNN_pX_doctor.TextGrid, eg_sNN_pX_patient.TextGrid
  notes/          eg_sNN_pX.json
  fields/         eg_sNN_pX.json
  metadata.csv    (no names; consent IDs only)
  SHA256SUMS.txt
```

Transcripts, notes and fields are also in this private GitHub repository. Audio is only in the encrypted batch.

## Steps

1. **Checksums** (before encryption):
   - Linux/macOS: `sha256sum audio/*.wav > SHA256SUMS.txt`
   - Windows PowerShell: `Get-FileHash -Algorithm SHA256 audio\*.wav | Format-Table Hash, Path -AutoSize > SHA256SUMS.txt`
2. **Encrypt** with 7-Zip (AES-256, file names hidden):
   - `7z a -t7z -mhe=on -p KATIB_EG_batch01.7z KATIB_EG_batch01/` (7-Zip asks for the password)
   - Use a long random password (at least 16 characters).
3. **Send the password by a different channel** (phone call or separate message), never with the file.
4. **Upload** through the channel IRYCIS provides (institutional SFTP or secure file share). Record the date in `metadata/metadata.csv` (`transferred_to_madrid`).
5. **IRYCIS confirms** receipt and runs `sha256sum -c SHA256SUMS.txt`. Keep their confirmation email.
6. **Clean up**: delete temporary unencrypted copies outside the project folder.

## Retention and deletion

- Retention period and deletion date as stated in the consent form (to be agreed with IRYCIS and the institution).
- At the end, IRYCIS confirms deletion in writing.

## Test transfer

Before the real batch, send one 10-second test recording through the full procedure and confirm the checksum matches (requirement R7).

## Fallback

If the institution does not approve the transfer in time, IRYCIS can share the Berta configuration so the pipeline runs on a machine in Egypt. In that case only transcripts, notes, extracted fields and scores are sent.

# Hindi sources

Everything needed to fix a Hindi line and rebuild the audio.

- `P_existing.txt` (one line per key, in the order of `p_keys.json` "existing") and `P_new.json`: Haathi's instructions.
- `D.json` picture names, `F.json` facts, `Q.json` true/false, `NT.json` numbers and clock times, `b2_small.json` section names, sounds, quiz and sort lines, story sums. `ALL_b2.json` is all of these merged (rebuild it after an edit).
- `RID.json`: riddles, three clues each.
- `stories_A*.json`: stories for ages 3 to 4; `stories_B*.json`: age 5. Pages line up one to one with `stories/pilot.js`. A page is a string, a question `[question, [options], after-the-answer]`, or `{"ctx","t"}`. `{word}` marks a word to tap and must be a key of `words` (same order as the English). `lab` renames picture labels.
- `en_b2.json`, `en_P.json`: the English each line replaces (for the review page).

To fix a line: edit the JSON, delete its mp3, run `tts.py` (voice `hf_beta`, needs kokoro-onnx and the model in /tmp/kk), then `bundle.py`. Digits are read as Hindi words (`numwords.json`). Stories use `SPEED=0.86`, everything else 0.9.

# TEXTLESSRAG

Speak a question about a document image, and hear the answer spoken back — with the document named as the source.

## Status

**Demonstration — small scale.**

This is our own small demonstration, built December 15, 2026. It runs end to end on this machine and the run is recorded in `docs/DEMO-RESULTS.md`. It is a demonstration, not a finished product.

**Read this plainly:** the upstream TextlessRAG research method answers spoken questions over document images *without* OCR and *without* speech-to-text. **This demo does not implement that method and does not claim it.** This demo demonstrates the user-facing road — speak → answer about a document image → hear the answer — using open tools that truly run on a CPU, with every step open and labelled: OCR reads the document, speech-to-text hears the question, word-matching retrieval finds the answer line, and text-to-speech speaks it.

## What works (proven by the recorded run)

- **Document images:** 2 original fictional documents in `samples/` — a clinic visit guide and an evacuation shelter notice, rendered cleanly with Pillow (big print, black on white).
- **OCR:** both images were read with RapidOCR (`make_samples.py --ocr`, following our MINICPM-OCR pipeline pattern). Real output is saved in `samples/output/ocr.json`: 18 lines indexed. Honestly: 16 of 18 lines were read exactly; one shelter line came back garbled at low confidence (0.531) and "10" was read as "l0". The demo questions do not depend on those lines.
- **Retrieval:** a small TF-IDF index over the OCR lines (adapted from our own RAG-ANYTHING edition, pure Python standard library). The answer quotes the best-matching OCR line and cites the document image it came from. No made-up text.
- **Typed questions:** `run_demo.py` asks 6 prepared questions. Recorded result: **6/6 passed** (expected document ranked first, expected keyword in the quoted line).
- **Spoken questions, closed loop:** the demo speaks each question to a WAV file with eSpeak NG, transcribes it with the Vosk small English model, answers from the transcript, and speaks the answer to a WAV. Recorded result: **2/2 passed.**
  - Spoken: *"What time does the clinic open on Saturday?"* (2.36 s WAV) → heard: *"what time does that leave it open on saturday"* → answer: *"On Saturday the clinic opens at 9 in the morning."* (spoken answer 2.58 s WAV)
  - Spoken: *"When is the free blood pressure check?"* (1.73 s WAV) → heard: *"there is the free blood pressure care"* → answer: *"Free blood pressure checks are held every Tuesday morning."* (spoken answer 2.95 s WAV)
  - The transcripts are imperfect — a robotic voice heard by a small speech model — but the key words survive, and word-matching retrieval still lands on the right line. That is the honest state of this demo, shown as-is.

## How to run

Typed questions need nothing beyond Python 3's standard library:

```bash
python3 voice_rag.py "What time does the clinic open on Saturday?"
python3 run_demo.py    # 6 typed checks; speech part SKIPs cleanly if tools are missing
```

### Speech setup (free and open-source, fully offline)

```bash
python3 -m venv speech-venv
speech-venv/bin/pip install -r requirements.txt
# Download the small English speech model (about 40 MB) and unzip it:
#   https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
# Place the unzipped folder beside voice_rag.py, or point to it:
export VOSK_MODEL_DIR=/path/to/vosk-model-small-en-us-0.15

speech-venv/bin/python run_demo.py    # full demo, typed + spoken
speech-venv/bin/python voice_rag.py --say "Where can pets stay at the shelter?" question.wav
speech-venv/bin/python voice_rag.py --ask-wav question.wav
speech-venv/bin/python voice_rag.py --speak-answer answer.wav "When does the shelter open?"
```

`--ask-wav` expects a 16 kHz mono 16-bit WAV (the format `--say` produces); it says so plainly and gives a conversion command if the file is different. If the speech tools are not installed, the speech commands fail with clear instructions — they never fake a result. Nothing leaves the device; there are no paid APIs.

Regenerating the samples (needs Pillow; OCR also needs rapidocr-onnxruntime):

```bash
python3 make_samples.py          # render the 2 document images
python3 make_samples.py --ocr    # render + OCR -> samples/output/ocr.json
```

## Honest ceilings

- **The upstream textless method is NOT implemented or claimed.** This demo uses OCR + speech-to-text + text-to-speech openly.
- **No generative LLM.** Answers are quoted OCR lines (extractive), not generated text.
- **Word-matching retrieval (TF-IDF), not embeddings.** A question phrased with very different words from the document may miss.
- **Speech is small-model quality.** eSpeak NG sounds robotic; the Vosk small model mishears words (see the real transcripts above). English only in this demo. The spoken questions in the demo were chosen from questions this setup can hear well enough; not every question will survive.
- **Clean rendered English documents only were tested** — big print, black on white, generated by us. Photographs of real paper, handwriting, other languages, and messy layouts are not tested and not claimed.
- **Small scale:** 2 documents, 18 OCR lines. This proves the road end to end; it is not a large-corpus system.

## The QUENNE direction

Voice is a first-class door in this fleet — the founder's SPEAK ruling stands on MY PERSONAL BUDDY and SG BIBLE. A future edition in this direction would let a person simply speak a question about a document and hear the answer, a true accessibility road.

## Upstream credit

This foundation studies and prepares around an open-source work that is **not ours**:

- **Upstream project:** TextlessRAG
- **Upstream home:** https://github.com/xiepeijinhit-hue/textlessrag
- **Upstream license:** as stated in the upstream repository (not confirmed at founding; check the upstream LICENSE before any use)

All credit for the upstream work belongs to its authors. No upstream code is copied into this repository, and nothing here presents their work as ours. Before any future use, the upstream license must be read and followed in full.

The open tools this demo actually runs — RapidOCR, Vosk, eSpeak NG (via espeakng-loader), and Pillow — belong to their own projects under their own licenses; see `LICENSE-NOTE.md`.

## In this repository

- `voice_rag.py` — the engine: TF-IDF retrieval over OCR lines, extractive answers with document citations, speech in (Vosk) and speech out (eSpeak NG), clear errors when speech tools are missing
- `run_demo.py` — the demo harness: 6 typed checks + 2 closed-loop spoken checks, PASS/FAIL
- `make_samples.py` — renders the 2 sample document images; `--ocr` also runs RapidOCR into `samples/output/ocr.json`
- `samples/clinic-guide.png`, `samples/shelter-notice.png` — the original fictional document images
- `samples/output/ocr.json` — the real OCR output used by the engine
- `requirements.txt` — speech/OCR/sample dependencies (typed questions need none of them)
- `docs/DEMO-RESULTS.md` — the full real output of the recorded demo run
- `docs/WAVE-PLAN.md` — the Wave 2 plan, with the true results added
- `LICENSE-NOTE.md` — whose words are whose, in plain language

---

*Founded by Nick Santiago · QUENNE Initiative · December 14, 2026. Demonstration edition built December 15, 2026.*

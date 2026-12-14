# Wave Plan — TEXTLESSRAG

Part of the **Multimodal Foundations Program** (founder's order, Dec 15, 2026):
build the buildable foundation repositories into working editions, in waves,
honestly labelled at their true scale. Wave 1 (LOCALMIND / PRIVATE-DOCUMENT-QA,
MINICPM-OCR, RAG-ANYTHING) was built first. This repository is **Wave 2**.

## Wave 2 target — demonstration scale

A demo pipeline for speech-based Q&A over document images, in the direction of
upstream TextlessRAG (xiepeijinhit-hue/textlessrag — license unconfirmed; it
must be read and honoured before any use of upstream material):

1. A small set of document images (our own generated samples).
2. Speech in: a spoken question captured or supplied as audio; free/open
   speech-to-text that honestly runs in the CPU workshop (e.g. a small
   whisper-class model) converts it to text — the demo does **not** claim the
   upstream's textless method; it demonstrates the user-facing road
   (speak → answer about a document image) with the tools that truly run here.
3. The document side reuses the fleet's own working pieces: the MINICPM-OCR
   pipeline for document text, and the RAG-ANYTHING retrieval core for
   answering with citations.
4. Spoken answer out via free text-to-speech available in the workshop.

## Evidence required before any status change

- The demo must run end to end on the sample set, with the run recorded:
  questions asked, transcripts produced, answers given, sources cited.
- The README status line changes only to what the run proves, labelled
  **"Demonstration — small scale"**.

## Honest ceilings

- The upstream TextlessRAG method (direct speech-to-document interpretation
  without OCR/ASR) is a research system; this edition demonstrates the
  experience, not that method, and will say so.
- If no speech model honestly runs in the workshop, the wave stops at a
  documented design + partial pipeline, labelled as such.

*Plan written Dec 15, 2026. Status remains: foundation — not yet built.*

## Results — Dec 15, 2026 (Wave 2 build)

The demonstration was built and run. Status changed from foundation to
**Demonstration — small scale**, exactly as far as the run proves:

- **Speech tools honestly ran in the workshop:** eSpeak NG (via
  espeakng-loader 0.2.4) for speech out and Vosk 0.3.45 with
  vosk-model-small-en-us-0.15 for speech in, fully offline, small
  models only. No fallback road was needed.
- **Documents:** 2 original fictional document images (clinic visit
  guide, evacuation shelter notice) rendered with Pillow, OCR'd with
  RapidOCR (real output in `samples/output/ocr.json`): 18 lines
  indexed, 16 of 18 read exactly; one line garbled at low confidence
  (0.531) and "10" read as "l0" — recorded honestly in the README.
- **Typed questions:** 6/6 passed (expected document ranked first,
  expected keyword in the quoted answer line).
- **Closed-loop spoken questions:** 2/2 passed. Spoken question WAV →
  Vosk transcript → answer from transcript → spoken answer WAV, with
  real durations (questions 2.36 s and 1.73 s; answers 2.58 s and
  2.95 s). Transcripts were imperfect ("what time does that leave it
  open on saturday") but key words survived and retrieval landed on
  the right line. Full real output: `docs/DEMO-RESULTS.md`.

Ceilings that stand: the upstream textless method is not implemented
or claimed — this demo uses OCR + ASR + TTS openly; no generative
LLM; TF-IDF word-matching retrieval; robotic TTS and small-model ASR
(English only); clean rendered English documents only tested; 2
documents / 18 lines is demonstration scale, not a large corpus.

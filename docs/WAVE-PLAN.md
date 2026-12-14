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

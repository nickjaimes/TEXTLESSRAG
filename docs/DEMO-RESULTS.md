# Demo results — TEXTLESSRAG

Real output of the recorded run, December 15, 2026. Nothing here is
edited or invented; transcripts are shown exactly as the speech model
heard them.

Command (speech tools installed in that Python; see README "Speech
setup"). The same demo under a plain Python runs the typed part and
prints an honest SKIP for the speech part:

```bash
../venvs/speech/bin/python run_demo.py
```

Before this run, the sample images were rendered and OCR'd with
`make_samples.py --ocr` (RapidOCR): 18 lines indexed, 16 of 18 read
exactly; one shelter line garbled at low confidence (0.531) and "10"
read as "l0". The saved OCR output is `samples/output/ocr.json`.

The spoken-question and spoken-answer WAV files are written to a
temporary folder during the run and their durations printed below;
they are not kept in the repository. Re-running the demo reproduces
them.

```text
======================================================================
TEXTLESSRAG demo - Part 1: typed questions over document images
======================================================================
Indexed 18 OCR lines from 2 document images: ['clinic-guide.png', 'shelter-notice.png']

[1] PASS (top=clinic-guide.png score=0.579)
Question: What time does the clinic open on Saturday?

Answer (quoted from the document image):
  "On Saturday the clinic opens at 9 in the morning."

Sources (ranked):
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.579): "On Saturday the clinic opens at 9 in the morning."
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.263): "The clinic opens at 8 in the morning and closes at 6 in the evening."
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.133): "The shelter opens when the river warning reaches level three."

[2] PASS (top=clinic-guide.png score=0.730)
Question: When are the free blood pressure checks?

Answer (quoted from the document image):
  "Free blood pressure checks are held every Tuesday morning."

Sources (ranked):
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.730): "Free blood pressure checks are held every Tuesday morning."

[3] PASS (top=clinic-guide.png score=0.416)
Question: What should I bring to the clinic?

Answer (quoted from the document image):
  "Please bring your insurance card and medicine list to the clinic."

Sources (ranked):
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.416): "Please bring your insurance card and medicine list to the clinic."
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.279): "Bring drinking water, a flashlight, and a phone charger to the shelter."
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.211): "On Saturday the clinic opens at 9 in the morning."

[4] PASS (top=shelter-notice.png score=0.564)
Question: Where can pets stay at the shelter?

Answer (quoted from the document image):
  "Pets are welcome in hall B if they stay in a carrier."

Sources (ranked):
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.564): "Pets are welcome in hall B if they stay in a carrier."
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.153): "Riverside Evacuation Shelter - Resident Notice"
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.138): "The shelter can hold four hundred people safely."

[5] PASS (top=shelter-notice.png score=0.430)
Question: When does the shelter open?

Answer (quoted from the document image):
  "The shelter opens when the river warning reaches level three."

Sources (ranked):
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.430): "The shelter opens when the river warning reaches level three."
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.307): "On Saturday the clinic opens at 9 in the morning."
- samples/clinic-guide.png - Harbor Community Clinic - Visit Guide (score 0.272): "The clinic opens at 8 in the morning and closes at 6 in the evening."

[6] PASS (top=shelter-notice.png score=0.540)
Question: What time are hot meals served?

Answer (quoted from the document image):
  "Hot meals are served at 7 in the morning, noon, and 6 in the evening."

Sources (ranked):
- samples/shelter-notice.png - Riverside Evacuation Shelter - Resident Notice (score 0.540): "Hot meals are served at 7 in the morning, noon, and 6 in the evening."

Part 1 result: 6/6 typed questions passed.

======================================================================
TEXTLESSRAG demo - Part 2: closed-loop spoken questions
======================================================================

[spoken 1] PASS (top=clinic-guide.png score=0.401)
  Spoken question : "What time does the clinic open on Saturday?" (2.36 s WAV)
  Vosk transcript : "what time does that leave it open on saturday"
  Keywords heard  : ['time', 'open', 'saturday'] (need at least 2 of ['time', 'open', 'saturday'])
  Answer line     : "On Saturday the clinic opens at 9 in the morning."
  Spoken answer   : 2.58 s WAV

[spoken 2] PASS (top=clinic-guide.png score=0.449)
  Spoken question : "When is the free blood pressure check?" (1.73 s WAV)
  Vosk transcript : "there is the free blood pressure care"
  Keywords heard  : ['free', 'blood', 'pressure'] (need at least 2 of ['free', 'blood', 'pressure'])
  Answer line     : "Free blood pressure checks are held every Tuesday morning."
  Spoken answer   : 2.95 s WAV

Part 2 result: 2/2 spoken questions passed.

TOTAL: typed 6/6, speech 2/2.
```

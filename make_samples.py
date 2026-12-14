#!/usr/bin/env python3
"""
Generate the sample document images, and optionally OCR them.

The two documents are original and fictional, written for this demo.
Images are rendered cleanly with Pillow (big print, black on white).

Usage:
  python3 make_samples.py          # render samples/*.png (needs Pillow)
  python3 make_samples.py --ocr    # also OCR them (needs rapidocr-onnxruntime)
                                   # -> samples/output/ocr.json

OCR follows our MINICPM-OCR pipeline pattern: grayscale + autocontrast
preprocessing, RapidOCR engine, reading-order sort.
"""
import json
import os
import sys
import textwrap

BASE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.path.join(BASE, "samples")
OUT = os.path.join(SAMPLES, "output")

DOCUMENTS = [
    {
        "image": "clinic-guide.png",
        "title": "Harbor Community Clinic - Visit Guide",
        "lines": [
            "The clinic opens at 8 in the morning and closes at 6 in the evening.",
            "On Saturday the clinic opens at 9 in the morning.",
            "The clinic is closed all day on Sunday.",
            "Please bring your insurance card and medicine list to the clinic.",
            "Free blood pressure checks are held every Tuesday morning.",
            "The pharmacy counter closes at half past five in the evening.",
            "Children under twelve must come with a parent or guardian.",
            "For urgent help at night, call the night desk on 555 0142.",
        ],
    },
    {
        "image": "shelter-notice.png",
        "title": "Riverside Evacuation Shelter - Resident Notice",
        "lines": [
            "The shelter opens when the river warning reaches level three.",
            "Bring drinking water, a flashlight, and a phone charger to the shelter.",
            "Pets are welcome in hall B if they stay in a carrier.",
            "Hot meals are served at 7 in the morning, noon, and 6 in the evening.",
            "Please register at the main entrance desk when you arrive.",
            "Blankets and sleeping mats are provided free of charge.",
            "The shelter can hold four hundred people safely.",
            "Quiet hours begin at 10 at night so families can rest.",
        ],
    },
]

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]
BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def _font(candidates, size):
    from PIL import ImageFont

    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def render(doc, path):
    from PIL import Image, ImageDraw

    width, margin = 1700, 80
    title_font = _font(BOLD_CANDIDATES, 46)
    body_font = _font(FONT_CANDIDATES, 33)
    wrapped = []
    for line in doc["lines"]:
        wrapped.extend(textwrap.wrap(line, width=76) or [""])
    height = margin + 90 + len(wrapped) * 64 + margin
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.rectangle([30, 30, width - 30, height - 30], outline=(30, 30, 30), width=3)
    y = margin
    draw.text((margin, y), doc["title"], fill="black", font=title_font)
    y += 100
    for line in wrapped:
        draw.text((margin, y), line, fill="black", font=body_font)
        y += 64
    img.save(path)
    return img.size


def ocr_image(path):
    """RapidOCR with MINICPM-OCR-style preprocessing. Returns line dicts."""
    from PIL import Image, ImageOps
    from rapidocr_onnxruntime import RapidOCR

    img = Image.open(path).convert("L")
    img = ImageOps.autocontrast(img)
    w, h = img.size
    if min(w, h) < 800:
        img = img.resize((w * 2, h * 2), Image.LANCZOS)
    prepared = os.path.join(OUT, ".preprocessed.png")
    img.save(prepared)
    try:
        try:
            engine = RapidOCR(use_angle_cls=False)
        except TypeError:
            engine = RapidOCR()
        result, _elapsed = engine(prepared)
    finally:
        os.remove(prepared)
    blocks = []
    for box, text, conf in result or []:
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        blocks.append(
            {
                "text": text,
                "bbox": [int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))],
                "confidence": round(float(conf), 4),
            }
        )
    blocks.sort(key=lambda b: (round(b["bbox"][1] / 20.0), b["bbox"][0]))
    return blocks


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    for doc in DOCUMENTS:
        path = os.path.join(SAMPLES, doc["image"])
        size = render(doc, path)
        print(f"rendered {path} {size[0]}x{size[1]}")
    if "--ocr" in argv:
        documents = []
        for doc in DOCUMENTS:
            blocks = ocr_image(os.path.join(SAMPLES, doc["image"]))
            documents.append(
                {
                    "image": doc["image"],
                    "title": doc["title"],
                    "engine": "rapidocr-onnxruntime",
                    "lines": blocks,
                }
            )
            print(f"OCR {doc['image']}: {len(blocks)} lines")
            for b in blocks:
                print(f"  [{b['confidence']:.3f}] {b['text']}")
        out_path = os.path.join(OUT, "ocr.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "note": "Real RapidOCR output on the sample document images, "
                    "produced by make_samples.py --ocr. Lines are used as "
                    "retrievable passages by voice_rag.py.",
                    "documents": documents,
                },
                f,
                ensure_ascii=False,
                indent=2,
            )
        print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

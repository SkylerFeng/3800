# Course presentation

The current English presentation is in `english/`:

- `AIAA3800_Assistive_Smart_Glasses.pptx`: editable slides.
- `AIAA3800_Assistive_Smart_Glasses_EN.pdf`: rendered preview.
- `PAGE_PLAN.md`: purpose of each page region.
- `SPEAKER_NOTES.md`: English speaking script and timing.
- `render/contact-*.png`: visual overview.

The original course PPTX template is retained in `template/`. The main talk is 460 seconds plus a 20-second transition buffer, followed by two minutes of Q&A. Slides 7, 9 and 11 contain video placeholders; recordings and member names still need to be supplied.

For project facts and evidence boundaries, start with [the handover](../docs/PROJECT_HANDOVER_FOR_PRESENTATION.md). The bilingual university logo is preserved from the original template. Historical Chinese decks have been removed.

Rebuild with Python 3.10+ and `python-pptx==1.0.2` in a separate presentation environment, then run:

```bash
python presentation/english/build.py
libreoffice --headless --convert-to pdf --outdir presentation/english \
  presentation/english/AIAA3800_Assistive_Smart_Glasses.pptx
```

The generator uses the repository template by default; `AIAA3800_PRESENTATION_TEMPLATE` can select another local template. It overwrites generated slides and notes, so retain manual PowerPoint edits before rebuilding. A project-level bundle can be recreated locally with `python scripts/package_handover.py`; it excludes credentials, runtime models and development SDKs.

# Thyroid Follow-up QA

An educational Streamlit demo showing how slice selection, caliper placement,
and nodule selection can affect thyroid ultrasound follow-up measurements.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Try the demo

Start with S00 → S04. The same synthetic nodule measures 12.2 mm at
baseline and 17.2 mm at follow-up because the second slice passes closer
to its center. The simulated 3D nodule stays the same size.

Turn on **Reveal reference annotations** to see the supplied overlays.
The app calculates the measurement difference and displays reference
labels from the dataset. It does not run an AI model.

Synthetic data only. For education, not clinical use.
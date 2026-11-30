from pathlib import Path
import json

import streamlit as st
from PIL import Image


st.set_page_config(page_title="Thyroid Follow-up QA", layout="wide")

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "thyroid_followup_synthetic 2"


@st.cache_data
def load_data():
    with (DATASET / "annotations.json").open() as f:
        annotations = json.load(f)
    with (DATASET / "comparisons.json").open() as f:
        comparisons = json.load(f)
    frames = {frame["frame_id"]: frame for frame in annotations["frames"]}
    return annotations, comparisons, frames


def display_length(frame):
    value = frame.get("simulated_observed_length_mm")
    return f"{value:.1f} mm" if isinstance(value, (int, float)) else "Not available"


annotations, comparisons, frames = load_data()
documented_pairs = comparisons["comparisons"]
pair_labels = [f'{pair["prior_id"]} → {pair["current_id"]}' for pair in documented_pairs]
default_index = pair_labels.index("S00 → S04") if "S00 → S04" in pair_labels else 0

st.title("Thyroid Follow-up QA")
st.caption("Synthetic data only — educational QA demo, not for clinical use.")
st.info("Reference labels come from the supplied dataset annotations; they are not produced by an AI model.")

selected_label = st.selectbox("Documented prior/follow-up pair", pair_labels, index=default_index)
pair = documented_pairs[pair_labels.index(selected_label)]
prior = frames[pair["prior_id"]]
followup = frames[pair["current_id"]]

st.subheader(selected_label)
columns = st.columns(2)
for column, role, frame in zip(columns, ("Prior / baseline", "Follow-up"), (prior, followup)):
    with column:
        st.markdown(f"**{role}: {frame['frame_id']}**")
        st.image(Image.open(DATASET / frame["image"]), use_container_width=True)
        st.write(f"Timepoint: month {frame.get('simulated_month', 'Not available')}")
        st.write(f"Observed length: {display_length(frame)}")

prior_length = prior.get("simulated_observed_length_mm")
followup_length = followup.get("simulated_observed_length_mm")
if isinstance(prior_length, (int, float)) and isinstance(followup_length, (int, float)):
    difference = followup_length - prior_length
    st.metric("Observed measurement difference", f"{difference:+.1f} mm")
else:
    st.metric("Observed measurement difference", "Not available")

if selected_label == "S00 → S04":
    with st.expander("Why slice position changes the measurement"):
        video_path = ROOT / "thyroid_slice_3d.mp4"
        if video_path.is_file():
            st.video(str(video_path))
        else:
            st.caption("The slice-position video is not available.")

reveal = st.toggle("Reveal reference annotations", value=False)
if reveal:
    st.subheader("Reference annotations")
    st.caption("These labels and overlays are reference data supplied with the synthetic dataset.")
    annotation_columns = st.columns(2)
    for column, role, frame in zip(annotation_columns, ("Prior / baseline overlay", "Follow-up overlay"), (prior, followup)):
        with column:
            st.markdown(f"**{role}: {frame['frame_id']}**")
            st.image(Image.open(DATASET / frame["overlay"]), use_container_width=True)
            st.write(f"Selected nodule: {frame.get('selected_nodule_id', 'Not documented')}")
            st.write(f"Border assessable: {'Yes' if frame.get('border_assessable') is True else 'Not assessable' if frame.get('border_assessable') is False else 'Not documented'}")

    st.markdown("**Documented scenario**")
    st.write(f"Nodule identity: {pair.get('identity', 'Not documented').replace('_', ' ')}")
    st.write(f"Slice relationship: {pair.get('slice', 'Not documented').replace('_', ' ')}")
    st.write(f"Caliper status: {pair.get('caliper', 'Not documented').replace('_', ' ')}")
    st.write(f"Example: {pair.get('example', 'Not documented')}")

    if prior.get("border_assessable") is False or followup.get("border_assessable") is False:
        st.warning("Border assessment: Not assessable")

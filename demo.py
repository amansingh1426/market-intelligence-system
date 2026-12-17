import json
from pathlib import Path
import streamlit as st
from train import predict

st.title("Financial text sentiment")
st.caption("Experimental binary classifier. No price forecasts.")
path = Path("models/sentiment.json")
if not path.exists():
    st.info("Train a local model first. See docs/MODEL_CARD.md.")
    st.stop()
text = st.text_area("Post")
if text.strip():
    st.write(["Negative", "Positive"][predict(json.loads(path.read_text()), text)])

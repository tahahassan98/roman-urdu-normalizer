import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.normalizer import Normalizer
from src.preprocess import tokenize

st.set_page_config(page_title="Roman Urdu Normalizer", layout="wide")
st.title("Roman Urdu Slang & Contraction Normalizer")

normalizer = Normalizer(str(ROOT / "data" / "lexicon.csv"))
text = st.text_area("Roman Urdu text likhein:", "mje bht ni pta, ap kab ao gi?")

if st.button("Normalize"):
    tokens = tokenize(text)
    norm_tokens, logs = normalizer.normalize_tokens(tokens)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Original")
        st.write(text)
    with col2:
        st.subheader("Normalized")
        st.write(normalizer.normalize_text(text))
    with st.expander("Normalization Logs"):
        st.json(logs)

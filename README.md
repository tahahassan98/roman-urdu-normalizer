# Roman Urdu Slang & Contraction Normalizer

A deterministic, rule-based Roman Urdu slang and contraction normalization pipeline built for BS-AI coursework. It prioritizes precision and reproducibility using regex tokenization, a CSV-backed lexicon, context-aware ambiguity abstention (such as contextual resolution for `kr`), automated evaluation scripts, and an interactive Streamlit demo.

## Authors
* **Taha Hassan** (`B23F0446AI139`)
* **Hammad Khalid** (`B23F0985AI200`)

## Project Structure
* `src/preprocess.py` — Regex-based tokenization and text preprocessing
* `src/normalizer.py` — Lexicon lookup with context-aware ambiguity abstention
* `src/evaluate.py` — Evaluation runner generating `outputs/predictions.csv` and `outputs/error_analysis.csv`
* `app/streamlit_app.py` — Interactive Streamlit UI with side-by-side comparison and normalization logs
* `data/lexicon.csv` — Slang and contraction mapping table
* `data/dataset.csv` — Evaluation pairs (`original`, `reference`)
* `outputs/predictions.csv` — Model predictions and exact-match flags
* `outputs/error_analysis.csv` — Mismatched samples for error inspection
* `requirements.txt` — Python dependencies

## Setup & Usage
1. Create and activate the virtual environment, then install dependencies from `requirements.txt`.
2. Run the evaluation pipeline:
   ```powershell
   python src\evaluate.py

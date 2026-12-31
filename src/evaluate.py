import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.normalizer import Normalizer
from src.preprocess import tokenize


def evaluate(dataset_path: str, lexicon_path: str, out_dir: Path) -> dict:
    df = pd.read_csv(dataset_path)
    norm = Normalizer(lexicon_path)

    total_tokens = matching_tokens = exact_matches = 0
    tp_edits = fp_edits = fn_edits = 0
    rows, errors = [], []

    for _, row in df.iterrows():
        orig, ref = str(row["original"]), str(row["reference"])
        pred = norm.normalize_text(orig)

        orig_toks, ref_toks, pred_toks = tokenize(orig), tokenize(ref), tokenize(pred)
        for i in range(max(len(orig_toks), len(ref_toks), len(pred_toks))):
            o = orig_toks[i] if i < len(orig_toks) else ""
            r = ref_toks[i] if i < len(ref_toks) else ""
            p = pred_toks[i] if i < len(pred_toks) else ""
            if r:
                total_tokens += 1
                if p == r:
                    matching_tokens += 1
            if (p != o) and p == r:
                tp_edits += 1
            elif (p != o) and p != r:
                fp_edits += 1
            elif (r != o) and not (p != o):
                fn_edits += 1

        is_exact = pred.strip() == ref.strip()
        exact_matches += int(is_exact)
        rec = {"id": row.get("id", ""), "original": orig, "pred": pred, "reference": ref, "exact_match": is_exact}
        rows.append(rec)
        if not is_exact:
            errors.append(rec)

    out_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out_dir / "predictions.csv", index=False)
    pd.DataFrame(errors).to_csv(out_dir / "error_analysis.csv", index=False)

    return {
        "token_accuracy": round(matching_tokens / total_tokens, 4) if total_tokens else 0.0,
        "edit_precision": round(tp_edits / (tp_edits + fp_edits), 4) if (tp_edits + fp_edits) else 0.0,
        "edit_recall": round(tp_edits / (tp_edits + fn_edits), 4) if (tp_edits + fn_edits) else 0.0,
        "exact_match_rate": round(exact_matches / len(df), 4) if len(df) else 0.0,
        "total_errors": len(errors),
    }


if __name__ == "__main__":
    metrics = evaluate(
        str(ROOT / "data" / "dataset.csv"),
        str(ROOT / "data" / "lexicon.csv"),
        ROOT / "outputs",
    )
    print(metrics)

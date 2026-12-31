import pandas as pd
from src.preprocess import tokenize, detokenize


class Normalizer:
    def __init__(self, csv_path: str):
        df = pd.read_csv(csv_path)
        self.rules = {}
        self.ambiguous = set()
        for _, row in df.iterrows():
            key = str(row["informal"]).strip().lower()
            val = str(row["normalized"]).strip()
            self.rules[key] = val
            if str(row.get("is_ambiguous", "")).strip().lower() == "true":
                self.ambiguous.add(key)

    def normalize_tokens(self, tokens: list[str]) -> tuple[list[str], list[dict]]:
        out = []
        logs = []
        for i, tok in enumerate(tokens):
            low = tok.lower()
            next_tok = tokens[i + 1].lower() if i + 1 < len(tokens) else ""

            if low not in self.rules:
                out.append(tok)
                continue

            target = self.rules[low]
            if low in self.ambiguous:
                if low == "kr" and next_tok in {"lia", "liya", "do", "lo", "na", "lena", "dena"}:
                    out.append(target)
                    logs.append({"pos": i, "from": tok, "to": target, "rule": "context_kr"})
                else:
                    out.append(tok)
                    logs.append({"pos": i, "from": tok, "to": tok, "rule": "abstain"})
                continue

            out.append(target)
            logs.append({"pos": i, "from": tok, "to": target, "rule": "lexicon"})

        return out, logs

    def normalize_text(self, text: str) -> str:
        tokens = tokenize(text)
        norm_tokens, _ = self.normalize_tokens(tokens)
        return detokenize(norm_tokens)

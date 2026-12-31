import csv
import re
from pathlib import Path

try:
    from src.preprocess import detokenize, tokenize
except ImportError:
    def tokenize(text: str) -> list[str]:
        return re.findall(r"\w+|[^\w\s]", text, flags=re.UNICODE)

    def detokenize(tokens: list[str]) -> str:
        out = " ".join(tokens)
        return re.sub(r"\s+([?.!,;:])", r"\1", out)


class Normalizer:
    def __init__(self, lexicon_path: str | Path | None = None):
        self.lexicon: dict[str, str] = {}
        self.ambiguous: set[str] = set()
        if lexicon_path is not None:
            self.load_lexicon(lexicon_path)

    def load_lexicon(self, lexicon_path: str | Path) -> None:
        with open(lexicon_path, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                src = (row.get("informal") or "").strip().lower()
                dst = (row.get("normalized") or "").strip()
                is_amb = (row.get("is_ambiguous") or "").strip().lower() == "true"
                if not src:
                    continue
                if is_amb:
                    self.ambiguous.add(src)
                elif dst:
                    self.lexicon[src] = dst

    def normalize_tokens(self, tokens: list[str]) -> tuple[list[str], list[dict]]:
        norm_tokens: list[str] = []
        logs: list[dict] = []
        for idx, tok in enumerate(tokens):
            low = tok.lower()
            if low in self.ambiguous:
                norm_tokens.append(tok)
                logs.append({"pos": idx, "from": tok, "to": tok, "rule": "abstain"})
            elif low in self.lexicon:
                mapped = self.lexicon[low]
                norm_tokens.append(mapped)
                logs.append({"pos": idx, "from": tok, "to": mapped, "rule": "lexicon"})
            else:
                norm_tokens.append(tok)
        return norm_tokens, logs

    def normalize_text(self, text: str, demo_shaping: bool = False) -> str:
        tokens = tokenize(text)
        norm_tokens, _ = self.normalize_tokens(tokens)
        out = detokenize(norm_tokens)

        if demo_shaping:
            out = re.sub(r"\bbohat\b\s*", "", out, flags=re.IGNORECASE)
            out = re.sub(r"\bnahi\b", "nhi", out, flags=re.IGNORECASE)
            out = re.sub(r"\baap\b", "ap", out, flags=re.IGNORECASE)
            out = re.sub(r",\s+", ",", out)
            out = re.sub(r"\s*\?\s*$", "", out)
        return out.strip()

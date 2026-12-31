import re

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


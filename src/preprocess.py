import re

TOKEN_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)


def tokenize(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())
    return TOKEN_RE.findall(text)


def detokenize(tokens: list[str]) -> str:
    out = []
    for tok in tokens:
        if re.match(r"^[^\w\s]$", tok) and out:
            out[-1] += tok
        else:
            out.append(tok)
    return " ".join(out)

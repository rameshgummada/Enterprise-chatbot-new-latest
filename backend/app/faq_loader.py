import pandas as pd


def load_faq(path: str = "data/faq.csv"):
    df = pd.read_csv(path)
    required = {"question", "answer"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"FAQ CSV is missing required columns: {', '.join(sorted(missing))}")
    return [
        {"question": str(q), "answer": str(a)}
        for q, a in zip(df["question"], df["answer"])
    ]

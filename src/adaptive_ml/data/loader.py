# Is function ki responsibilities:
# 1. Dataset path receive karna.
# 2. File existence verify karna.
# 3. CSV load karna.
# 4. DataFrame return karna.

import pandas as pd
from pathlib import Path

def load_dataset(path: str | Path) -> pd.DataFrame:
    """
    Load a CSV dataset and return it as a Pandas DataFrame.
    """

    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only csv files are supported")

    df = pd.read_csv(file_path)

    return df
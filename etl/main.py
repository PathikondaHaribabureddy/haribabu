import sys
import pandas as pd
from typing import Iterable

def transform(df: pd.DataFrame) -> pd.DataFrame:
    if 'first_name' in df.columns and 'last_name' in df.columns:
        df = df.copy()
        df['full_name'] = df['first_name'].fillna('') + ' ' + df['last_name'].fillna('')
    return df

def run(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)
    df = transform(df)
    df.to_parquet(output_path, index=False)

def _cli(argv: Iterable[str]):
    if len(argv) < 3:
        print("Usage: python -m etl.main <input.csv> <output.parquet>")
        return 2
    run(argv[1], argv[2])
    return 0

if __name__ == '__main__':
    raise SystemExit(_cli(sys.argv))

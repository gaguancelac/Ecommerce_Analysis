import pandas as pd
import os

files = os.listdir('data')
for f in sorted(files):
    df = pd.read_csv(f'data/{f}')
    print(f'{f}: {len(df):,} rows, {len(df.columns)} cols')
import pandas as pd
from etl.main import transform

def test_transform_adds_full_name():
    df = pd.DataFrame({'first_name': ['A'], 'last_name': ['B']})
    out = transform(df)
    assert 'full_name' in out.columns
    assert out.loc[0, 'full_name'] == 'A B'

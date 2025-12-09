import numpy as np
import pandas as pd
import pytest

from Mojule import sum_cor_res



test_df = pd.DataFrame({'fuck': [1, 0, 1], 
                        'shit': [1, 1, 1]})

def test_sum_cor_res():
    out = sum_cor_res(test_df)

    assert type(out) == pd.core.series.Series
    assert out.iloc[0] == 2
    assert out.iloc[1] == 3
    assert out.nunique() == 2


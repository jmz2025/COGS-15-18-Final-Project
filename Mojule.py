import numpy as np
import pandas as pd

def sum_cor_res(df, profanity=True):
    """Given a set of words and its profaneness,
    determine how many correct responses each 
    participant scored in that set.

    Parameters
    ----------
    df : PANDAS Dataframe
        The specific set of words participants
        guessed on.
    profanity : bool
        Whether the set of words given was
        a profane set or not. Default value
        is True.

    Returns
    -------
    output : int
        The sum of how many correct answers
        were inputted into the dataframe, 
        organized by order of words.
    """
    if profanity == True:
        output = df.sum()
    if profanity == False:
        output = 12 - df.sum()
    return output
import math

import pandas as pd

from src.analysis import maks_hr, srednie_hr


def ramka(wartosci_hr):
    return pd.DataFrame(
        {"czas (s)": range(len(wartosci_hr)), "HR (bpm)": wartosci_hr},
        dtype=float,
    )


def test_srednia_i_maksimum_typowe_dane():
    df = ramka([60, 90, 120])
    assert srednie_hr(df) == 90
    assert maks_hr(df) == 120


def test_braki_sa_pomijane():
    df = ramka([60, None, 120])
    assert srednie_hr(df) == 90
    assert maks_hr(df) == 120


def test_pusta_ramka_zwraca_nan():
    df = ramka([])
    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))


def test_same_braki_zwracaja_nan():
    df = ramka([None, None, None])
    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))

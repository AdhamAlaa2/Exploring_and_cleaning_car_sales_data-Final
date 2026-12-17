import numpy as np
import pandas as pd

from clean_cars import PLN_PER_EUR, clean, flag_impossible


def sample():
    row = dict(Price=50000, Currency="PLN", Condition="Used", Vehicle_brand="Opel", Vehicle_model="Astra",
               Vehicle_version=None, Vehicle_generation=None, Production_year=2015, Mileage_km=100000.0,
               Power_HP=120.0, Displacement_cm3=1600.0, CO2_emissions=140.0, Drive="Front wheels",
               Transmission="Manual", Type="compact", Doors_number=5.0, Origin_country="Germany",
               First_owner="Yes", First_registration_date=None)
    changes = [{}, {"Power_HP": np.nan, "First_owner": None, "Origin_country": None, "Doors_number": np.nan},
               {"Condition": "New", "Mileage_km": np.nan, "Production_year": 2021},
               {"Type": "coupe", "Power_HP": 300.0, "Doors_number": 2.0}, {"Type": "coupe", "Power_HP": np.nan, "Mileage_km": 5.0},
               {"Price": 10000, "Currency": "EUR", "Mileage_km": np.nan}, {"Price": 1}, {"Price": 900000}]
    return pd.DataFrame([{"Index": i, **row, **c} for i, c in enumerate(changes)])


def test_clean_fills_gaps_without_inventing_facts():
    df = clean(sample())
    assert df.isna().sum().sum() == 0
    assert df.loc[1, "Power_HP"] == 120 and df.loc[4, "Power_HP"] == 300  # from the same car type
    assert df.loc[1, "Doors_number"] == 5
    assert df.loc[1, "First_owner"] == "Not stated" and df.loc[1, "Origin_country"] == "Not stated"
    assert df.loc[2, "Mileage_km"] == 0  # new car
    assert df.loc[5, "Mileage_km"] == 100000  # same production year
    assert df.loc[5, "Price_PLN"] == 10000 * PLN_PER_EUR


def test_only_impossible_rows_are_flagged():
    assert flag_impossible(clean(sample())).tolist() == [False] * 6 + [True, False]

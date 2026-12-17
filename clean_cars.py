"""Cleaning steps for the Poland car ads dataset (Car_sale_ads.csv)."""
import pandas as pd

PLN_PER_EUR = 4.5  # approximate rate, only used to compare the few ads priced in EUR
CURRENT_YEAR = 2021  # the ads were collected in 2021


def fill_by_group(df, column, group, how):
    """Fill gaps with the median or most common value of the same group, then of the whole column."""
    if how == "median":
        filled = df[column].fillna(df.groupby(group)[column].transform("median"))
        return filled.fillna(df[column].median())
    common = df.dropna(subset=[column]).groupby(group)[column].agg(lambda s: s.mode().iloc[0])
    return df[column].fillna(df[group].map(common)).fillna(df[column].mode().iloc[0])


def clean(ads):
    df = ads.drop(columns=["Index", "Vehicle_version", "Vehicle_generation", "First_registration_date"],
                  errors="ignore").drop_duplicates().reset_index(drop=True)

    df["Price_PLN"] = df["Price"].where(df["Currency"] == "PLN", df["Price"] * PLN_PER_EUR)

    # Unknown stays visible: only "Yes" is ever recorded, so a gap does not mean "Yes".
    df["First_owner"] = df["First_owner"].fillna("Not stated")
    df["Origin_country"] = df["Origin_country"].fillna("Not stated")
    df["CO2_missing"] = df["CO2_emissions"].isna()

    df.loc[df["Mileage_km"].isna() & (df["Condition"] == "New"), "Mileage_km"] = 0
    df["Mileage_km"] = fill_by_group(df, "Mileage_km", "Production_year", "median")
    for column in ["Power_HP", "Displacement_cm3", "CO2_emissions"]:
        df[column] = fill_by_group(df, column, "Type", "median")
    for column in ["Doors_number", "Drive", "Transmission"]:
        df[column] = fill_by_group(df, column, "Type", "mode")
    return df


def flag_impossible(df):
    """Rows that must be typing errors. Expensive or old cars are unusual, not wrong, so they stay."""
    return ((df["Price_PLN"] < 500) | (df["Mileage_km"] > 1_000_000) | ~df["Power_HP"].between(5, 1600)
            | (df["Displacement_cm3"] > 9000) | (df["CO2_emissions"] > 1000) | ~df["Doors_number"].between(1, 6)
            | ~df["Production_year"].between(1915, CURRENT_YEAR))

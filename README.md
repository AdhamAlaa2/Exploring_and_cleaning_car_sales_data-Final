# Exploring and cleaning car sales data

Cleans 208,304 Polish car ads with pandas and explores price, mileage and power.

Everything is in `Car Sales Data Manipulation.ipynb`, the cleaning is in `clean_cars.py`.

## Notes

- the data isn't in the repo, download `Car_sale_ads.csv` from [Kaggle](https://www.kaggle.com/datasets/bartoszpieniak/poland-cars-for-sale-dataset) into this folder
- the notebook has no saved results yet, I only ran it on a small made-up table
- first owner in the data is only ever "Yes", so the gaps are "Not stated", not "Yes"
- prices in EUR are converted to PLN (about 4.5) so all prices can be compared
- new cars with no mileage get 0 km, not the average
- only impossible values are removed, expensive cars are real cars not outliers
- missing doors get the most common value for that car type

Tests: `python -m pytest`

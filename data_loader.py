import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "historical_data.csv"

data = pd.read_csv(file_path)

print(data.head())
print(data.info())

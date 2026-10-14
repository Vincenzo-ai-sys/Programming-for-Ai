
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Set dataset and figure folder paths
DATA_PATH = Path("week06/data/processed/students_clean.csv")
FIGURE_DIR = Path("week07/figures")

# Create figures folder if it does not exist
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

print("Libraries imported successfully!")
print("Figures folder is ready.")

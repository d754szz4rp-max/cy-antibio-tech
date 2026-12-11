# CY-Antibio-Tech

## Description
This program analyses the results of an experiment on mice treated with either an antibiotic cocktail or a placebo. It reads a CSV file containing live bacteria counts, filters the data, saves the filtered data in CSV files and generates three graphs.

On every graph, red is the antibiotic group and blue is the placebo group.

## Project structure

```
cy-antibio-tech/
├── main.py      # the program
├── README.md
├── input/       # input CSV file
├── images/      # generated graphs
└── output/      # generated CSV files
```

## How to run

1. Install Python [version] and matplotlib (`pip install matplotlib`).
2. Copy the CSV file into the `input/` folder.
3. In `main.py`, change the line `INPUT_FILE = "input/data_small.csv"` to the name of your file.
4. Run `main.py` from the project fol

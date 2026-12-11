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
5. 
## Generated results

In `images/`:
- `fecal_live_bacteria.png`: area between the minimum and maximum curves, plus the mean curve, for each group (fecal samples)
- `caecum_live_bacteria.png`: box plot of the caecum, with every sample displayed
- `ileum_live_bacteria.png`: same box plot for the ileum

In `output/`:
- `fecal_filtered.csv`: mouse_id, treatment, experimental_day, counts_live_bacteria
- `caecum_filtered.csv`: treatment, counts_live_bacteria
- `ileum_filtered.csv`: treatment, counts_live_bacteria

Values are separated by semicolons.

## Limitations

- The name of the CSV file is written in the code and has to be changed by hand.
- For the box plots (caecum and ileum), day 0 is hard-coded.
- The list of days for the fecal graph is built from the antibiotic group only: if a day is missing in the placebo group, the program stops with an error.
- The program computes a log10: it stops if a bacteria count is equal to 0.
- The code is not split into functions.
- The comparison of the `treatment` value is not written the same way in the fecal part (case-insensitive) and in the organs part (case-sensitive).

## Credits

Program written by [your name] and [your partner's name] for the CY-Antibio-Tech project (préING2, 2026-2027).
An AI assistant (Claude) was used to understand and correct the code (relative paths, folders, CSV files, box colours).
Documentation used: https://matplotlib.org/


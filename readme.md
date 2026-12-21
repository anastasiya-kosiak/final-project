# Palmer Penguins project

In this project, I analysed body measurements of 344 penguins from three species in Antarctica.

## How to run
 
You need Python 3.10 or newer. From the project folder:
 
```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate           # Windows
 
# 2. Install the libraries
pip install -r requirements.txt
 
# 3. Run the whole project
python scripts/main.py
```

## Project structure
 
```
data/penguins.csv      the dataset with 344 rows
scripts/load_data.py   load the CSV and cleans missing values
scripts/analysis.py    answer required questions Q1-Q5 and my own questions R1-R2
scripts/plots.py       build plots and saved them to the "results" folder
scripts/main.py        run everything in order
results/               saved plots
```

## The data
 
**Source:** Palmer Penguins dataset. The data was collected by Dr. Kristen Gorman
at Palmer Station, Antarctica (Palmer Station LTER), in 2007-2009, and published
as the `palmerpenguins` package by Allison Horst, Alison Hill and Kristen Gorman.
I saved it to `data/penguins.csv` once with:
 
```python
import palmerpenguins
palmerpenguins.load_penguins().to_csv("data/penguins.csv", index=False)
```
 
**One row = one penguin** that the researchers caught and measured.
 
| Column | Meaning |
|---|---|
| `species` | Adelie, Chinstrap or Gentoo |
| `island` | island where the penguin was measured: Biscoe, Dream or Torgersen |
| `bill_length_mm` | length of the bill (beak), in millimetres |
| `bill_depth_mm` | height of the bill from top to bottom, in millimetres |
| `flipper_length_mm` | length of the flipper (wing), in millimetres |
| `body_mass_g` | body mass, in grams |
| `sex` | male or female |
| `year` | year of the measurement (2007, 2008 or 2009) |
 
The dataset has 344 rows, 4 numeric measurement columns and 3 category columns.
 
**Missing values and what I did with them:**
 
- 2 penguins have no measurements at all. I **dropped** them, because there is
  nothing to analyse. 342 penguins are left.
- 9 more penguins have measurements but no recorded sex. I **kept** them and
  labelled their sex as `"unknown"`, because their measurements are still useful
  for Q1-Q5. I leave them out only in R1, where sex matters.
 
## Required questions
 
### Q1: Basic statistics of the measurements
 
| | bill length (mm) | bill depth (mm) | flipper length (mm) | body mass (g) |
|---|---|---|---|---|
| min | 32.1 | 13.1 | 172 | 2700 |
| max | 59.6 | 21.5 | 231 | 6300 |
| mean | 43.92 | 17.15 | 200.92 | 4201.75 |
| median | 44.45 | 17.30 | 197.00 | 4050.00 |
 
For all four measurements the mean and median are close (less than 4% apart),
so there are no extreme outliers. Body mass has the biggest gap: the mean is
higher than the median, so it is a little skewed to the right. The histogram
(`results/hist_body_mass.png`) shows why: most penguins weigh 3000-4000 g, and
a second, smaller group (the Gentoo penguins) weighs 4500-6000 g and pulls
the mean up.
 
### Q2: The 3 heaviest and 3 lightest penguins
 
| | species | island | sex | body mass (g) |
|---|---|---|---|---|
| heaviest | Gentoo | Biscoe | male | 6300 |
| | Gentoo | Biscoe | male | 6050 |
| | Gentoo | Biscoe | male | 6000 |
| lightest | Chinstrap | Dream | female | 2700 |
| | Adelie | Biscoe | female | 2850 |
| | Adelie | Biscoe | female | 2850 |
 
All three heaviest penguins are Gentoo males. All three lightest are females.
The heaviest penguin weighs more than twice as much as the lightest one.
 
### Q3: Number of penguins and mean body mass per species
 
| species | count | mean body mass (g) |
|---|---|---|
| Adelie | 151 | 3700.7 |
| Chinstrap | 68 | 3733.1 |
| Gentoo | 123 | 5076.0 |
 
Adelie and Chinstrap penguins weigh almost the same. Gentoo penguins are about
1.35 kg heavier on average. Plot: `results/bar_mean_mass_by_species.png`.
 
### Q4: How many penguins weigh more than 4500 g?
 
**115 of 342 penguins (33.6%)** weigh more than 4500 g. 106 of them are Gentoo,
only 7 are Adelie and 2 are Chinstrap. So "heavy" almost means "Gentoo".
 
### Q5: Are flipper length and body mass related?
 
The correlation is **0.87**, a strong positive relationship: penguins with
longer flippers are usually heavier. Plot: `results/scatter_flipper_vs_mass.png`.
 
Correlation is not causation: long flippers do not make a penguin heavy. Both
are probably caused by a third thing, the overall size of the bird (and its
species).
 
## My own questions
 
### R1: In every species, are males heavier than females? By how much?
 
**Why I asked:** in Q2 all the heaviest penguins were male and all the lightest
were female. I wanted to check if this is true inside each species too.
 
**Code:** `show_mass_difference_by_sex()` in `scripts/analysis.py`. Plot:
`results/bar_mass_by_sex.png`.
 
| species | female (g) | male (g) | difference (g) | difference (%) |
|---|---|---|---|---|
| Adelie | 3368.8 | 4043.5 | 674.7 | 20.0 |
| Chinstrap | 3527.2 | 3939.0 | 411.8 | 11.7 |
| Gentoo | 4679.7 | 5484.8 | 805.1 | 17.2 |
 
**Answer:** yes, males are heavier in all three species. The gap is biggest for
Gentoo in grams (805 g), but biggest for Adelie in percent (20%). Chinstrap has
the smallest difference. What surprised me: a male Adelie (4044 g) weighs more
on average than a female Chinstrap (3527 g), even though the two species have
almost the same average mass.
 
### R2: Are bill length and bill depth related?
 
**Why I asked:** I expected that a longer bill is also a deeper (thicker) bill.
 
**Code:** `show_bill_correlation_by_species()` in `scripts/analysis.py`. Plot:
`results/scatter_bill_length_vs_depth.png`.
 
| group | correlation |
|---|---|
| all penguins together | -0.24 |
| Adelie | 0.39 |
| Chinstrap | 0.65 |
| Gentoo | 0.64 |
 
**Answer:** this result surprised me the most. If I take all penguins together,
the correlation is **negative** (-0.24): longer bills seem to be *less* deep.
But inside each species the correlation is **positive** (0.39 to 0.65). This
happens because Gentoo penguins have long but flat bills, while Adelie penguins
have short but deep bills. Mixing the species creates a false trend. This is
called **Simpson's paradox**. The lesson: always check whether a hidden group
(here, species) changes the result.
 
## Conclusions
 
- Species is the most important factor for size. Gentoo penguins are much
  heavier (about 5.1 kg) than Adelie and Chinstrap (about 3.7 kg).
- Males are heavier than females in every species, by 12-20%.
- Flipper length and body mass are strongly related (r = 0.87).
- Looking at all penguins together can hide or reverse a relationship that is
  true inside every species (from research questions #2, Simpson's paradox).
 
## Problems I had and how I solved them
 
- **Printed tables were cut off.** `df.head()` showed `...` instead of all
  columns. Using `df.head().to_string()` prints every column.

 
## AI usage
I used AI (Claude) to generate the template for this readme.md file. Also, I used Claude when I had questions Python syntax and which functions to use to implement the project.

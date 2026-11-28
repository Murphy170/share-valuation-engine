# Python Learning Path

Learning happens through the project: each phase teaches exactly what the next milestone needs. Plan on two sessions of about 90 minutes per week, fitted around work, coaching and time away.

## Coming from R and C++

| Concept | R | C++ | Python |
|---|---|---|---|
| Assign a variable | `x <- 5` | `int x = 5;` | `x = 5` |
| List / vector | `c(1, 2, 3)` | `std::vector<int>{1,2,3}` | `[1, 2, 3]` |
| Indexing starts at | 1 | 0 | **0** |
| Key–value lookup | `list(a = 1)` | `std::map` | `{"a": 1}` (a *dict*) |
| Loop | `for (i in 1:3)` | `for (int i=0; i<3; i++)` | `for i in range(3):` |
| Function | `f <- function(x) x^2` | `int f(int x) {return x*x;}` | `def f(x): return x ** 2` |
| Data table | `data.frame` | — | `pandas.DataFrame` |
| Blocks | `{ }` | `{ }` | **indentation** (4 spaces) |
| Install a package | `install.packages("x")` | — | `pip install x` |

The two habits most likely to trip you up are zero-based indexing and indentation defining code blocks.

## Phase 0: Set up and run the first script (week of 30 November)

- Open the repository in GitHub Codespaces (see README) and run `python step01_prices.py --demo`.
- Read `step01_prices.py` top to bottom. Every line is commented; note anything unclear.
- **Done when:** the script runs and you can explain what each function does in one sentence.

## Phase 1: Python foundations (10–20 December)

Learn variables, lists, dicts, loops, `if` statements, functions and f-strings.

- [Official Python tutorial](https://docs.python.org/3/tutorial/), sections 3–5
- [Automate the Boring Stuff with Python](https://automatetheboringstuff.com), chapters 1–6 (free online)
- **Exercise:** write `gordon_growth(dividend, r, g)` returning D₁ / (r − g), and make it raise an error when g ≥ r.
- **Milestone 2 starts here.**

## Phase 2: pandas and NumPy (21 December – 3 January)

Learn DataFrames, selecting columns and rows, `.pct_change()`, `.rolling()`, `.merge()`, and NumPy arrays.

- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Python for Data Analysis](https://wesmckinney.com/book/), chapters 4–5 (free online, by the creator of pandas)
- **Exercise:** add a Sharpe ratio column to the Step 1 risk summary.
- **Milestone 3 (DCF) starts here.**

## Phase 3: Simulation (January)

Learn `numpy.random`, vectorised calculations, percentiles, and plotting with matplotlib.

- **Exercise:** simulate 10,000 dividend growth rates from a normal distribution and plot the resulting DDM values as a histogram.
- **Milestone 4 (Monte Carlo) starts here.**

## Phase 4: Writing code like a professional (late January – February)

Learn modules, tests with `pytest`, Git branches and commits, and scheduled runs with GitHub Actions.

- **Exercise:** write a test proving that the beta of an index against itself is 1.
- **Milestones 5 and 6.**

## Rules for learning

1. Type code yourself rather than copying it.
2. When stuck for more than 20 minutes, ask Claude, but ask for an explanation, not just the fix.
3. Commit working code at the end of every session, however small the change.

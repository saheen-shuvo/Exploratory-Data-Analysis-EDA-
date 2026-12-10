# EDA & Feature Engineering — Learning Notes

This repository is a personal, hands-on learning journey through exploratory data analysis (EDA) and the data-preparation techniques used before building machine-learning models. It is organized as short Python examples and a Jupyter notebook, with notes alongside the code to explain the ideas being practiced.

The examples are learning material, not a packaged application or a complete end-to-end machine-learning pipeline. Some scripts are illustrative starting points and may need their data paths, column names, or variables adapted before they run.

## What you'll find here

| Area | Topics and examples |
| --- | --- |
| **EDA** | Dataset shape and inspection, missing values and duplicates, statistical summaries, univariate and multivariate analysis, histograms, density plots, and profiling with `ydata-profiling` |
| **Feature engineering** | Selecting features and a target, train/test splitting, numerical and categorical missing-value imputation, and missingness indicators |
| **Categorical encoding** | Ordinal encoding, one-hot encoding, and notes on label encoding |
| **Feature scaling** | Min-max, standard, and robust scaling, plus an example of applying different transformations with `ColumnTransformer` |
| **Outlier handling** | Z-score and IQR detection, and percentile-based clipping (winsorization) |

## Repository guide

```text
.
├── EDA/                         # Exploratory data analysis notes and examples
├── Encoding/                    # Categorical encoding examples
├── Feature Engineering/         # Feature selection, splitting, and imputation
├── Outlier Detection/           # Outlier detection and treatment
├── Scaling/                     # Scaling and ColumnTransformer examples
└── FE_1(_Starter,_Train_Test_and_Handling_Missing_Values)_.ipynb
                                  # Notebook: starter workflow, splitting, and
                                  # missing-value handling
```

The files are intentionally split by topic so you can study or adapt one concept at a time. There is no single entry point that runs the entire repository.

## Getting started

Use Python 3 and install the libraries used by the examples:

```bash
python -m venv .venv
```

Activate the environment, then install the core dependencies:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

For the data-profiling example in `EDA/Y_Data_Profiling.py`, install its optional dependency:

```bash
python -m pip install ydata-profiling
```

Start the notebook from the repository root:

```bash
jupyter notebook "FE_1(_Starter,_Train_Test_and_Handling_Missing_Values)_.ipynb"
```

To try an individual script, run it from the repository root so its relative data path resolves as expected. For example:

```bash
python "Feature Engineering/Train_Test_Split.py"
```

## Data files and adapting examples

No datasets are included in this repository. Before running an example, provide a compatible CSV file and check the `pd.read_csv(...)` call and expected columns in that file:

- The notebook expects `titanic_data_updated.csv`.
- Several examples expect `titanic.csv` or `titanic_data.csv`.
- Other EDA and outlier examples use `data.csv` or `marks.csv`; these are generic/example-specific inputs.

Put the required CSV in the repository root, or update the path in the relevant example. The examples also use different column names—for example, Titanic-oriented scripts refer to columns such as `Survived`, `Age`, `Fare`, `Embarked`, and `Sex`. Generic examples may contain placeholder names such as `Variable1` and `Category`.

These are independent practice files rather than a coordinated package. A few snippets rely on variables or columns established in another lesson, or are intended to be adapted; inspect the file before running it, and execute notebook cells in order.

## Suggested learning path

1. Start with the concepts and inspection examples in `EDA/`.
2. Move to feature selection, train/test splitting, and missing-value handling in `Feature Engineering/` and the notebook.
3. Study categorical transformations in `Encoding/`.
4. Compare the scaling approaches in `Scaling/`.
5. Finish with detection and treatment examples in `Outlier Detection/`.

As you continue learning, use the comments and code as a starting point: experiment with the data, compare methods, and record what you observe.

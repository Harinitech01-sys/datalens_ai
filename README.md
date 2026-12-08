# DataLens

DataLens is a local, browser-based workspace for uploading tabular data and
exploring its structure, quality, statistics, visualizations, and basic
machine-learning results.

## Technology stack

- **Language:** Python 3
- **Web application:** Flask with Jinja templates
- **Data processing:** pandas and NumPy
- **Charts:** Matplotlib, Seaborn, and Bokeh
- **Machine learning:** scikit-learn
- **Excel input:** openpyxl, through pandas
- **PDF reports:** ReportLab
- **Frontend:** HTML, CSS, and JavaScript
- **Tests:** Python `unittest`

Dependencies are listed in `requirements.txt`. Versions are not currently
pinned.

## Requirements

- Python 3 and pip
- A modern web browser
- CSV or Excel (`.xlsx`) data to analyze

## Install and run on Windows

Open PowerShell in the project directory:

```powershell
cd D:\dev\DataLens
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

If PowerShell blocks virtual-environment activation, use Command Prompt:

```bat
cd /d D:\dev\DataLens
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

## Dataset-to-report process

1. **Upload a dataset.** On the home page, choose a `.csv` or `.xlsx` file.
   The maximum upload size is 50 MB.
2. **Load and prepare it for display.** The app saves the uploaded file under
   `data/uploads/`, reads it with pandas, trims whitespace from column names,
   and makes duplicate names unique.
3. **Review the dataset.** The Dataset and Explore pages show a preview,
   detected column types, missing values, duplicate rows, and summary
   statistics.
4. **Prepare and explore.** Use the available pages to inspect data quality,
   create visualizations, review distributions and relationships, and run
   multivariate, PCA, classification, or regression analyses.
5. **Review findings.** The Insights and Report pages summarize dataset
   metrics and generated findings.
6. **Export.** Download a PDF report from the Report page.

## Application pages

- **Dataset:** dataset dimensions, sample rows, and column details.
- **Explore:** column types and profiling information.
- **Prepare:** dataset quality indicators and data-preparation tools.
- **Visualize:** standard charts such as histograms, box plots, bar charts,
  scatter plots, and line plots.
- **Statistics:** numerical and categorical summaries.
- **Relationships:** numerical, categorical, and mixed-variable analysis.
- **Multivariate:** correlation matrix and pair-plot analysis.
- **PCA:** principal component analysis.
- **ML Lab:** classification and regression workflows.
- **Insights:** automatically generated findings.
- **Report:** consolidated summary and PDF download.

## Project structure

```text
DataLens/
├── app.py                    # Flask application, upload handling, and routes
├── requirements.txt          # Python dependencies
├── data/
│   ├── sample/               # Sample datasets
│   └── uploads/              # Uploaded datasets
├── modules/
│   ├── dimensionality/       # PCA and preprocessing
│   ├── machine_learning/     # Classification, regression, evaluation
│   ├── multivariate/         # Correlation and pair-plot analysis
│   ├── relationships/        # Numeric, categorical, and mixed analysis
│   ├── statistics/           # Descriptive, distribution, and outlier analysis
│   └── visualization/        # Matplotlib, Seaborn, and Bokeh charts
├── pages/                    # Page-level Python modules
├── templates/                # Jinja HTML templates
├── static/
│   ├── css/                  # Application styles
│   ├── js/                   # Browser-side behavior
│   └── charts/               # Generated chart assets
├── utils/                    # Validation, formatting, and session helpers
├── outputs/
│   ├── charts/               # Chart output directory
│   ├── exports/              # Export output directory
│   └── reports/              # Generated PDF reports
├── notebooks/                # Analysis notebooks
├── assets/                   # Project assets, including screenshots
└── tests/                    # Automated tests
```

## Run tests

From the project directory:

```powershell
python -m unittest discover -s tests -v
```

## Data storage and limitations

- In local development, uploaded files are stored in `data/uploads/`. On
  Vercel, files are read directly from the upload stream because the deployed
  application filesystem is not persistent.
- The currently active dataset is held in application memory. Restarting the
  app clears it. Vercel may handle requests in different serverless instances,
  so the active dataset is not guaranteed to persist between pages. Reliable
  multi-page deployed analysis requires shared persistent storage.
- The app is designed for local, single-user use. It does not provide
  per-user dataset isolation or persistent analysis sessions.
- `app.py` starts Flask with debug mode enabled. Use this for local
  development only; do not expose the debug server to the public internet.
- Only CSV and `.xlsx` uploads are supported. Legacy `.xls` and other formats
  are not accepted.

## Troubleshooting

- If a file is rejected, confirm it is a CSV or `.xlsx` file and is smaller
  than 50 MB.
- If an Excel file cannot be read, confirm it is a valid `.xlsx` workbook and
  that dependencies from `requirements.txt` are installed.
- If a CSV cannot be read, check that it is a valid, consistently delimited
  text file.
- Read the terminal output where `python app.py` is running for server-side
  error details.

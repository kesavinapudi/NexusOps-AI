# NexusOps AI

### Retail & Supply Chain Intelligence Platform

NexusOps AI is an end-to-end analytics and AI portfolio project that combines retail analytics, data engineering, machine learning, inventory optimization, and local generative AI.

## Key Results

| Metric | Result |
|---|---:|
| Products analyzed | 3,049 |
| Retail stores | 10 |
| States | 3 |
| Historical units sold | 66,927,173 |
| Weekly sales records | 8,476,220 |
| Pricing records | 6,841,121 |
| Automated tests passed | 15 |
| Interactive dashboard modules | 8 |

## Platform Features

- Executive Overview
- Sales Analytics
- Product Intelligence
- Store Performance
- Machine Learning Demand Forecasting
- Inventory Optimization and Monte Carlo Simulation
- SQL and Local AI Business Copilot
- Data Quality Monitoring

## Machine Learning Results

| Model | MAE | RMSE |
|---|---:|---:|
| Linear Regression | 46.36 | 57.93 |
| Moving Average | 47.92 | 58.00 |
| Random Forest | 48.01 | 59.77 |
| Previous Week Baseline | 54.38 | 69.11 |

Random Forest achieved an 11.71% reduction in MAE compared with the previous-week baseline on the evaluated product-store series.

## Technology Stack

Python, SQL, SQLite, Pandas, NumPy, Scikit-learn, Streamlit, Plotly, Matplotlib, Ollama, Qwen 2.5, Git and GitHub.

## System Architecture

See [Architecture Documentation](docs/architecture.md).

## Installation

Clone the repository:

```bash
git clone https://github.com/kesavinapudi/NexusOps-AI.git
cd NexusOps-AI
```

Create a virtual environment on Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Download the M5 Forecasting Accuracy dataset from Kaggle:

https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

Create the data and models directories if they do not exist: 

    mkdir data
    mkdir models

Place these files inside the data directory:

- calendar.csv
- sales_train_evaluation.csv
- sell_prices.csv

Run the automated pipeline:

```bash
python run_pipeline.py
```

For local AI functionality, install Ollama and download the model:

```bash
ollama pull qwen2.5:3b
```

Launch the dashboard:

```bash
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Windows users can also run launch_dashboard.bat.

## Automated Testing

```bash
python -m unittest discover -s tests -v
```

## Limitations

- Historical data rather than live retail transactions.
- Forecasting currently focuses on one product-store combination.
- Future forecasts refer to the historical dataset timeline.
- Inventory quantities and cost assumptions are simulated.
- AI-generated explanations may contain inaccuracies.
- Verified SQL results are the authoritative source for sales statistics.
- Local deployment has been tested; public hosting is not yet available.

## License

MIT License for project source code. The original dataset remains subject to its respective terms.

## Author

Kesav Inapudi

Master's in Business Analytics | Webster University

Focused on Data Analytics, Data Engineering, Business Intelligence and Applied AI.

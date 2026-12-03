# NexusOps AI

An intelligent retail analytics and supply chain
decision-support platform.

## Project Status
Under active development.

## Business Objective
Transform historical retail data into actionable
insights for demand forecasting, inventory planning
and business decision-making.

## Completed Features
- Data ingestion using Python and Pandas
- Data quality validation
- Business KPI analysis
- Product category performance analysis
- Store and regional sales analysis
- Monthly sales trend visualization

## Dataset
M5 Forecasting - Walmart historical retail data.

- 3,049 unique products
- 10 retail stores
- 3 US states
- 66.9 million units sold
- 59.2 million daily product-store observations

Source:
https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

Raw datasets are not distributed in this repository.

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Git and GitHub

## Planned Features
- SQL analytics
- Automated data pipelines
- Interactive business dashboard
- Machine learning demand forecasting
- Inventory optimization simulations
- AI-powered business assistant

## Installation

Create a Python 3.14 virtual environment and run:

    python -m pip install -r requirements.txt

Obtain the dataset from Kaggle under its applicable
terms and place the required CSV files in data/.

Run the initial inspection:

    python src/01_data_inspection.py

## License
MIT license applies to the project code,
not the third-party dataset.
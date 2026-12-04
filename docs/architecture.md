# NexusOps AI - System Architecture



## Architecture Overview



```mermaid

flowchart TD

    A[M5 Retail Dataset] --> B[Python Data Processing]

    B --> C[Data Quality Validation]

    C --> D[SQLite Data Warehouse]

    D --> E[SQL Business Analytics]

    D --> F[Demand Forecasting]

    F --> G[Inventory Optimization]

    E --> H[AI Business Copilot]

    I[Ollama - Qwen 2.5 3B] --> H

    E --> J[Streamlit Dashboard]

    F --> J

    G --> J

    H --> J

```



## Technology Stack



- Python and Pandas: Data processing

- SQLite: Data storage

- SQL: Business analytics

- Scikit-learn: Demand forecasting

- NumPy: Inventory simulation

- Plotly and Streamlit: Interactive dashboards

- Ollama and Qwen 2.5: Local AI inference

- Unittest: Automated validation

- Git and GitHub: Version control



## Validation



- 15 automated tests passed

- Eight dashboard modules manually tested

- SQL-verified historical sales statistics



## Limitations



- Historical M5 retail data

- Inventory and cost assumptions are simulated

- Forecasting prototype covers one product-store pair

- AI-generated insights require verification

- Local AI requires Ollama

- Public deployment has not been completed




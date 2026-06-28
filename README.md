# Sales Analytics Dashboard 📊

An interactive, production-ready sales monitoring application built using Python, Streamlit, and Plotly. This dashboard provides a modular architecture to load flat sales transactions, filter datasets dynamically by categories, and visualize performance benchmarks.

## 📁 Project Workspace Layout
* `app/dashboard.py` - Core web layout, metric formatting, and visualization panels.
* `app/database.py` - Data engine handling safe, cached I/O loading pipelines.
* `data/sales_data.csv` - Target database flat file recording sales logs.
* `notebooks/` - Workspace area reserved for isolated exploratory data analysis (EDA).

## 🚀 Getting Started

### 1. Installation
Install the necessary system dependencies cataloged in the requirements file:
```bash
py -3.13 -m pip install pandas numpy streamlit plotly openpyxl
```

### 2. Launch the Application
Boot up the local web deployment engine from your terminal window prompt:
```bash
py -3.13 -m streamlit run app/dashboard.py
```

## 🛠️ Tech Stack Features
* **Frontend UI Engine:** Streamlit
* **Data Processing Layer:** Pandas / Numpy
* **Vector Graph Visualization:** Plotly Express
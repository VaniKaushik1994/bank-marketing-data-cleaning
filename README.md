# Bank Marketing Campaign Data Cleaning & ETL Pipeline

## 📌 Project Overview
Personal loans are a major revenue stream for banks. To optimize future marketing campaigns, a UK-based bank collected customer data from a recent personal loan campaign (`bank_marketing.csv`). 

The goal of this project is to clean, reformat, and normalize the raw dataset into three structured tables (`client.csv`, `campaign.csv`, and `economics.csv`) with strict data types. This normalized schema allows the bank to smoothly ingest the data into a **PostgreSQL database** and easily append results from future campaigns.

---

## 📂 Repository Structure
```text
├── data/
│   ├── input/                     # Raw input dataset   
│     ├── bank_marketing.csv       # Raw input dataset
│   ├── output/                    # Cleaned client demographic data
|       ├── client.csv             # Cleaned client demographic data
│       ├── campaign.csv           # Cleaned marketing campaign interaction data
│       └── economics.csv          # Cleaned macroeconomic indicators
├── main.py                        # Jupyter Notebook containing the ETL & cleaning pipeline
└── README.md                      # Project documentation

How to run the code:
1. Install Pandas: python -m pip install pandas / pip install pandas
2. Install Numpy: python -m pip install numpy / pip install numpy

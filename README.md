IPL AI Dashboard

Project Overview

The IPL AI Dashboard is an interactive data visualization application developed using Streamlit, Pandas, and Plotly. The dashboard analyzes IPL match data from 2008 to 2022 and provides meaningful insights through KPIs, visualizations, and interactive filters.

Dataset Overview

- Dataset Name: IPL Matches Dataset (2008–2022)
- Source: Kaggle
- Total Records: 950 Matches
- Total Teams: 18
- Total Venues: 49
- Seasons Covered: 2008–2022

Features

Dataset Overview

- Display dataset information
- Show sample records
- Display number of rows and columns

Data Cleaning

- Missing value analysis
- Duplicate record detection

Key Performance Indicators (KPIs)

- Total Matches
- Total Teams
- Total Venues

Interactive Filters

- Season-wise filtering

Visualizations

1. Team Wins Analysis
2. Toss Decision Distribution
3. Top Venues Analysis
4. Matches by Season
5. Margin Distribution

Technologies Used

- Python
- Pandas
- Streamlit
- Plotly

Installation

Install the required packages:

pip install -r requirements.txt

Run the Application

python -m streamlit run app.py

Project Structure

AI_Dashboard/
│
├── app.py
├── IPL.csv.csv
├── requirements.txt
├── README.md
└── screenshots/

Author

Masthanvali N

Conclusion

This dashboard helps users analyze IPL match data through interactive charts, filters, and statistical insights. It provides an easy way to understand team performance, venue trends, and season-wise match statistics.
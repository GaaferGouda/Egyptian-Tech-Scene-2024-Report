# Software Engineer Salary Analysis and EDA Dashboard

This project provides a comprehensive exploratory data analysis of software engineer salary data, focusing on the extraction and transformation of unstructured salary strings into actionable numerical insights. It evaluates the distribution of compensation across the industry and employs statistical methods, including correlation and regression analysis, to determine the relationship between company ratings and salary levels. The final implementation includes an interactive dashboard that allows users to visualize trends and key performance indicators within the tech employment market.

## Project Features
* **Data Cleaning:** Automated handling of missing values and duplicate records.
* **Salary Parsing:** Custom regex logic to convert string-based salary ranges (e.g., "$100K-$150K") into numerical floats for statistical processing.
* **Univariate Analysis:** Detailed examination of salary distribution, including mean, median, and outlier detection.
* **Bivariate Analysis:** Statistical correlation tests between company ratings and offered compensation.
* **Interactive Dashboard:** A Streamlit web application for real-time data exploration and visualization.

## Repository Structure
* `Software_Engineer_Salaries_Full_EDA.ipynb`: The original Jupyter Notebook containing the full data science workflow.
* `app.py`: The Python script for the interactive Streamlit dashboard.
* `requirements.txt`: List of Python dependencies required to run the project.
* `Software Engineer Salaries.csv`: The raw dataset used for the analysis.

## Setup and Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd <repository-folder>

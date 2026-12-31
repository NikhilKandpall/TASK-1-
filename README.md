# Task 1: Data Cleaning and Preprocessing

## Project Overview

This project focuses on cleaning and preprocessing the Customer Personality Analysis dataset using Python and Pandas.

## Dataset

- **Dataset:** Customer Personality Analysis
- **Original file:** `marketing_campaign.csv`
- **Total records:** 2,240
- **Total columns:** 29

## Tools and Technologies

- Python
- Pandas
- VS Code

## Data Cleaning Steps

1. Loaded and inspected the dataset.
2. Identified missing values.
3. Replaced 24 missing values in the `Income` column using the median.
4. Checked for duplicate records.
5. Removed leading and trailing whitespace from text columns.
6. Converted `Dt_Customer` into datetime format.
7. Standardized column names to lowercase.
8. Validated column data types.
9. Saved the cleaned dataset as a CSV file.

## Final Results

- **Total records:** 2,240
- **Total columns:** 29
- **Missing values:** 0
- **Duplicate rows:** 0
- **Output file:** `cleaned_data/marketing_campaign_cleaned.csv`

## How to Run

1. Install Python and Pandas.
2. Place the original CSV file in the project directory.
3. Run the following command:

```bash
python data_cleaning.py
```

## Project Structure

```text
TASK-1-/
│
├── marketing_campaign.csv
├── data_cleaning.py
├── README.md
│
└── cleaned_data/
    └── marketing_campaign_cleaned.csv
```

#  Task 1 - Netflix Movies and TV Shows

## Project Overview

This project focuses on cleaning and preprocessing the Netflix Movies and TV Shows dataset obtained from Kaggle. The objective of this task is to identify and handle common data quality issues such as missing values, duplicate records, inconsistent formatting, and incorrect data types using Python and Pandas.


## Dataset Information

* Dataset Name: Netflix Movies and TV Shows
* Source: Kaggle
* File Format: CSV
* Total Records: 8807
* Total Columns: 12


## Tools and Technologies Used

* Python
* Pandas
* VS Code


## Challenges Faced

During the project, I faced issues while converting date formats because some records contained extra spaces and inconsistent formatting. I solved this problem using `str.strip()` and `errors='coerce'` in Pandas.



## Data Cleaning Tasks Performed

### 1. Handling Missing Values

* Checked null values using `isnull().sum()`
* Filled missing values in:

  * Director
  * Cast
  * Country

### 2. Removing Duplicate Records

* Identified duplicate rows using `duplicated()`
* Removed duplicates using `drop_duplicates()`

### 3. Standardizing Text Data

* Converted country names into lowercase format for consistency

### 4. Date Format Conversion

* Converted the `date_added` column into datetime format using `pd.to_datetime()`

### 5. Renaming Column Headers

* Converted column names into lowercase
* Replaced spaces with underscores

### 6. Data Type Checking

* Verified dataset data types using `dtypes`


## Output

The cleaned dataset was successfully generated and saved as:

`cleaned_dataset.csv`

## Files Included

* cleaning.py`
* netflix_titles.csv`
* cleaned_dataset.csv`
* summary.txt`
* README.md`

## Learning Outcomes

Through this project, I learned:

* Data cleaning and preprocessing techniques
* Handling missing and inconsistent data
* Working with Pandas functions
* Preparing raw datasets for analysis
* Real-world dataset handling

## Conclusion

This project helped in understanding the importance of data preprocessing in data analytics. Clean and structured data improves the quality of analysis and helps in making accurate data-driven decisions.

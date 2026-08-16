# Customer Demographics Study

## Internship Project

**Intern ID:** CITS8470  
**Project:** Customer Demographics Study  
**Domain:** Data Analytics

## 1. Project Overview

This project studies customer demographic information to understand the distribution of customers by age, gender, city, occupation, income, and spending level. Python and Pandas are used for data analysis and Matplotlib is used for visualization.

The project is intentionally built at a basic/intermediate level, which is acceptable under the internship project guidance.

## 2. Objectives

- Understand the age distribution of customers.
- Compare customer counts by gender and city.
- Analyze average income across age groups.
- Identify high-spending customers.
- Present demographic findings through simple charts.

## 3. Technologies Used

- Python 3
- Pandas
- Matplotlib
- CSV dataset

## 4. Project Structure

```text
Customer_Demographics_Study_CITS8470/
├── data/
│   └── customer_demographics.csv
├── outputs/
│   ├── age_group_distribution.png
│   ├── gender_distribution.png
│   ├── city_distribution.png
│   ├── income_by_age_group.png
│   └── summary_metrics.csv
├── customer_demographics_analysis.py
├── requirements.txt
└── README.md
```

## 5. How to Run

```bash
pip install -r requirements.txt
python customer_demographics_analysis.py
```

The charts and summary file are generated inside the `outputs` folder.

## 6. Analysis Performed

### Age Group Distribution
Shows how customers are distributed across age groups.

### Gender Distribution
Compares the number of male and female customers.

### City Distribution
Shows which cities have the largest customer representation.

### Average Income by Age Group
Compares average monthly income across age groups.

### Summary Metrics
The project calculates total customers, common age group, common gender, common city, average income, and number of high-spending customers.

## 7. Key Findings

The dataset contains customers from several age groups and Indian cities. Working-age groups form a substantial portion of the sample, while students form a noticeable younger segment.

Higher-income groups are more frequently associated with high spending levels in this sample. These demographic patterns can help businesses design customer segments and targeted marketing strategies.

## 8. Conclusion

The project demonstrates a basic data analytics workflow: loading demographic data, summarizing customer characteristics, calculating group-level statistics, creating visualizations, and communicating business insights.

## 9. Internship Information

**Intern ID:** CITS8470  
**Project Title:** Customer Demographics Study

#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Employee Data Analysis
# 
# ## 1. Introduction
# This notebook performs basic employee data analysis using Python, Pandas and NumPy.
# 
# ## 2. Dataset Loading
# We load employee information from a CSV file.
# 
# ## 3. Data Exploration
# We explore employee names, ages, cities and salaries.
# 
# ## 4. Data Analysis
# We calculate salary statistics and analyze employees by city.
# 
# ## 5. Conclusion
# We summarize the key findings from the employee dataset.

# In[1]:


# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("../data/employees.csv")

# Display the dataset
print("Employee Dataset:")
display(df)

# Display first 5 records
print("\nFirst 5 Records:")
display(df.head())

# Check dataset information
print("\nDataset Information:")
df.info()


# In[2]:


# Employee Salary Analysis

# 1. Calculate average salary
average_salary = df["Salary"].mean()
print("Average Salary:", average_salary)

# 2. Calculate maximum salary
maximum_salary = df["Salary"].max()
print("Maximum Salary:", maximum_salary)

# 3. Calculate minimum salary
minimum_salary = df["Salary"].min()
print("Minimum Salary:", minimum_salary)

# 4. Calculate average age
average_age = df["Age"].mean()
print("Average Age:", average_age)

# 5. City-wise employee count
print("\nEmployees by City:")
display(df["City"].value_counts())

# 6. City-wise average salary
print("\nAverage Salary by City:")
display(df.groupby("City")["Salary"].mean())

# 7. Performance measurement using %timeit
print("\nPerformance Measurement:")
get_ipython().run_line_magic('timeit', 'df["Salary"].mean()')


# In[ ]:





# ## 6. Key Findings
# 
# 1. The dataset contains 5 employees.
# 2. The average employee salary is 54,600.
# 3. The highest salary is 65,000.
# 4. Chennai has the highest employee count with 2 employees.
# 5. The average employee age is 28.2 years.
# 
# ## 7. Conclusion
# 
# Pandas was used to analyze employee salary, age and city information.
# The analysis helped identify salary statistics and employee distribution across cities.

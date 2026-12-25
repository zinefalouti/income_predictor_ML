import pandas as p

#Loading the Dataset
df = p.read_csv('income_data.csv')

#Selecting Important Columns for Analysis for the target variable 'income_after_tax'
selected_columns = [
    'Weight',
    'Province',
    'Age_gap',
    'Gender',
    'Marital_status',
    'Highest_edu',
    'Work_ref',
    'Work_yearly',
    'Emp_week_ref',
    'Total_hour_ref',
    'paid_emp_ref',
    'self_emp_ref',
    'Immigrant',
    'Year_immigrant',
    'Childcare_expe',
    'Child_benefit',
    'Family_mem',
    'income_after_tax'
]

df_clean = df[selected_columns].copy()

#Second reduction for socio-economic factors
selected_columns = [
    'Weight',
    'Age_gap',
    'Gender',
    'Highest_edu',
    'Work_ref',
    'Total_hour_ref',
    'Immigrant',
    'Marital_status',
    'Province',
    'income_after_tax'
]

df_reduced = df[selected_columns].copy()
print(df_reduced.head())

print(f"Data Length Pre Outliers Study: {len(df_reduced)}")

#Quartile Analysis for the target variable 'income_after_tax'
Q1 = df_reduced['income_after_tax'].quantile(0.25)
Q2 = df_reduced['income_after_tax'].quantile(0.50)
Q3 = df_reduced['income_after_tax'].quantile(0.75)

print("Q1:", Q1)
print("Q2:", Q2)
print("Q3:", Q3)

'''
Q3 is almost twice the median value of Q2
This suggests a potentially right-skewed income distribution, where higher incomes stretch the upper end.

'''

#Standard Tukey's method for outlier detection

iqr = Q3 - Q1
lower_bound = Q1 - 1.5 * iqr
upper_bound = Q3 + 1.5 * iqr

print("IQR:", iqr)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)


#Clean the outliers from the dataset
income = df_reduced['income_after_tax'].dropna()

outliers = income[
    (income < -68552.50) |
    (income > 174987.50)
]

print("Number of outliers:", len(outliers))
print("Percentage:", round(len(outliers) / len(income) * 100, 2), "%")
print("Highest outliers:")
print(outliers.sort_values(ascending=False).head(10))

print(f"Data Length Post Outliers Study: {len(df_reduced)}")

#Export ready to train csv file
df_reduced.to_csv('income_data_clean.csv', index=False)

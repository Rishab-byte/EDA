import pandas as pd

data = pd.read_csv('employee_attrition_dirty_dataset_500_rows.csv')
data = data.drop_duplicates()

# even thoug the dataset contains outliers filling data besore clipping outliers wont effect the result as
# to fill missing values as we are using median which is not effected by outliers

data['Age'] = data['Age'].fillna(
    data['Age'].median())

data['Distance_From_Home'] = data['Distance_From_Home'].fillna(
    data['Distance_From_Home'].median())

data['Job_Satisfaction'] = data['Job_Satisfaction'].fillna(
    data['Job_Satisfaction'].mode()[0])

data['Training_Hours'] = data['Training_Hours'].fillna(
    data['Training_Hours'].median())

data['Monthly_Income'] = data['Monthly_Income'].fillna(
    data['Monthly_Income'].mode()[0])

data['Education_Level'] = data['Education_Level'].fillna(
    data['Education_Level'].mode()[0])

data['Monthly_Income'] = data['Monthly_Income'].fillna(
    data['Monthly_Income'].mode()[0])

q1 = data['Age'].quantile(0.25)
q3 = data['Age'].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = data[(data['Age'] < lower) |
                (data['Age'] > upper)]

print(outliers[['Employee_ID', 'Age']])

# clipping#############################################

# Age had 0 outliers, so no Age_Cleaned column created

##############################################

q1 = data['Monthly_Income'].quantile(0.25)
q3 = data['Monthly_Income'].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

data['Monthly_Income_Cleaned'] = data['Monthly_Income'].clip(
    lower=lower_bound,
    upper=upper_bound
)

#######################

q1 = data['Distance_From_Home'].quantile(0.25)
q3 = data['Distance_From_Home'].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

data['Distance_From_Home_Cleaned'] = data['Distance_From_Home'].clip(
    lower=lower_bound,
    upper=upper_bound
)

#######################

q1 = data['Training_Hours'].quantile(0.25)
q3 = data['Training_Hours'].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

data['Training_Hours_Cleaned'] = data['Training_Hours'].clip(
    lower=lower_bound,
    upper=upper_bound
)

data.to_csv('Cleaned_dataset.csv', index=False)

print(data.isnull().sum())

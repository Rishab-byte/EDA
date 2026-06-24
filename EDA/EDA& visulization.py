import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Cleaned_dataset.csv')

print(data[['Training_Hours', 'Performance_Rating', 'Age', 'Monthly_Income',
            'Years_At_Company',]].describe().to_string())

print(data[['Performance_Rating', 'Years_In_Current_Role', 'Distance_From_Home_Cleaned',
      'Overtime', 'Training_Hours_Cleaned']].describe().to_string())

plt.style.use('dark_background')

GRAPH_BG = '#121827'
FIG_BG = '#0b1120'

TEXT = '#f8fafc'
MUTED = '#94a3b8'

CYAN = '#2dd4bf'
BLUE = '#4f8cff'
GREEN = '#22c55e'
ORANGE = '#f59e0b'
RED = '#ef4444'

plt.rcParams.update({

    'figure.facecolor': FIG_BG,
    'axes.facecolor': GRAPH_BG,

    'axes.edgecolor': '#334155',

    'axes.labelcolor': TEXT,

    'xtick.color': MUTED,
    'ytick.color': MUTED,

    'text.color': TEXT,

    'axes.titleweight': 'bold',
    'axes.titlesize': 16,

    'font.size': 11,

    'grid.color': '#334155',
    'grid.alpha': 0.25
})


plt.figure(figsize=(12, 6))

plt.hist(
    data['Age'],
    bins=10,
    color=CYAN,
    edgecolor='#0b1120'
)

plt.title('Employee Age Distribution')
plt.xlabel('Age')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'age_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()
##################
gender_counts = data['Gender'].value_counts()

plt.figure(figsize=(12, 6))

plt.bar(
    gender_counts.index,
    gender_counts.values,
    color=[CYAN, BLUE]
)

plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'gender_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()
###
department_counts = data['Department'].value_counts()

plt.figure(figsize=(12, 6))

plt.bar(
    department_counts.index,
    department_counts.values,
    color=BLUE
)

plt.title('Department Distribution')
plt.xlabel('Department')
plt.ylabel('Employees')

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    'department_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


attrition_counts = data['Attrition'].value_counts()

colors = []

for value in attrition_counts.index:

    if value == 'No':
        colors.append(GREEN)

    else:
        colors.append(RED)

plt.figure(figsize=(12, 6))

plt.bar(
    attrition_counts.index,
    attrition_counts.values,
    color=colors
)

plt.title('Employee Attrition Distribution')
plt.xlabel('Attrition')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'attrition_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


attrition_dept = pd.crosstab(
    data['Department'],
    data['Attrition']
)

attrition_dept.plot(
    kind='bar',
    figsize=(12, 6),
    color=[GREEN, RED]
)

plt.title('Attrition by Department')
plt.xlabel('Department')
plt.ylabel('Employees')

plt.xticks(rotation=25)

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'attrition_department.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


plt.figure(figsize=(10, 6))

plt.hist(
    data['Monthly_Income_Cleaned'],
    bins=15,
    edgecolor='black'
)

plt.title('Monthly Income Distribution')
plt.xlabel('Income')
plt.ylabel('Employees')

plt.show()
##

plt.figure(figsize=(12, 6))

data.boxplot(
    column='Monthly_Income_Cleaned',
    by='Attrition',
    grid=False
)

plt.title('Monthly Income vs Attrition')
plt.suptitle('')

plt.xlabel('Attrition')
plt.ylabel('Monthly Income')

plt.tight_layout()

plt.savefig(
    'income_attrition.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


plt.figure(figsize=(12, 6))

plt.hist(
    data['Years_At_Company'],
    bins=10,
    color=ORANGE,
    edgecolor='#0b1120'
)

plt.title('Years at Company Distribution')
plt.xlabel('Years at Company')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'years_company_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


plt.figure(figsize=(12, 6))

data.boxplot(
    column='Years_At_Company',
    by='Attrition',
    grid=False
)

plt.title('Years at Company vs Attrition')
plt.suptitle('')

plt.xlabel('Attrition')
plt.ylabel('Years at Company')

plt.tight_layout()

plt.savefig(
    'years_company_attrition.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()

plt.figure(figsize=(12, 6))

plt.hist(
    data['Training_Hours_Cleaned'],
    bins=10,
    color=CYAN,
    edgecolor='#0b1120'
)

plt.title('Training Hours Distribution')
plt.xlabel('Training Hours')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'training_hours_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()

performance_counts = (
    data['Performance_Rating']
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(12, 6))

plt.bar(
    performance_counts.index,
    performance_counts.values,
    color=GREEN
)

plt.title('Performance Rating Distribution')
plt.xlabel('Performance Rating')
plt.ylabel('Employees')

plt.grid(axis='y')

plt.tight_layout()

plt.savefig(
    'performance_rating_distribution.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()


data['Job_Satisfaction_Score'] = data['Job_Satisfaction'].map({
    'Low': 1,
    'Medium': 2,
    'High': 3,
    'Very High': 4
})

data['Work_Life_Balance_Score'] = data['Work_Life_Balance'].map({
    'Poor': 1,
    'Fair': 2,
    'Good': 3,
    'Excellent': 4
})

data['Overtime_Flag'] = data['Overtime'].map({
    'No': 0,
    'Yes': 1
})

data['Attrition_Flag'] = data['Attrition'].map({
    'No': 0,
    'Yes': 1
})


numeric_cols = [
    'Age',
    'Monthly_Income_Cleaned',
    'Years_At_Company',
    'Years_In_Current_Role',
    'Distance_From_Home_Cleaned',
    'Training_Hours_Cleaned',
    'Performance_Rating',
    'Job_Satisfaction_Score',
    'Work_Life_Balance_Score',
    'Overtime_Flag',
    'Attrition_Flag'
]

corr_matrix = data[numeric_cols].corr()

plt.style.use('dark_background')

fig, ax = plt.subplots(figsize=(12, 8))

fig.patch.set_facecolor('#0b1120')
ax.set_facecolor('#111827')

sns.heatmap(
    corr_matrix,
    annot=True,
    fmt='.2f',
    cmap='coolwarm',
    linewidths=0.5,
    linecolor='#1f2937',
    cbar=True,
    square=False,
    annot_kws={
        'size': 9,
        'weight': 'bold'
    }
)

plt.title(
    'Employee Metrics Correlation Matrix',
    fontsize=20,
    fontweight='bold',
    color='white',
    pad=20
)

plt.xticks(rotation=45, ha='right', color='#e5e7eb')
plt.yticks(rotation=0, color='#e5e7eb')

plt.tight_layout()

plt.savefig(
    'correlation_heatmap.png',
    dpi=300,
    bbox_inches='tight',
    facecolor='#0b1120'
)

plt.show()

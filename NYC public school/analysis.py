import pandas as pd
import matplotlib.pyplot as plt
# Load the dataset
school=pd.read_csv('schools.csv')
# best Math Schools
best_math_school=school[school['average_math']>=640][['school_name','average_math']].sort_values(by='average_math',ascending=False)
print(best_math_school.iloc[0:10].set_index('school_name'))
best_math_school.plot(kind='bar',x='school_name',y='average_math',title='Top 10 Schools by Average Math Score',rot=45,)
plt.show()

# SAT Score Analysis
top_10_SAT = school[['school_name','borough']]
top_10_SAT['total_SAT'] = school['average_math'] + school['average_reading']
top_10_SAT = top_10_SAT.sort_values(by='total_SAT', ascending=False)
print(top_10_SAT.iloc[0:10].set_index('school_name'))

# brough with highest STD of SAT scores
largest_std_borough = top_10_SAT.groupby('borough')["total_SAT"].agg([ "std" , "mean"]).nlargest(1, 'std')
print(largest_std_borough)
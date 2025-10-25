import pandas as pd

# Create a dataset with student data
data = {'Name': ['Avia', 'Alexsandra', 'Isaria'],
        'Age': [12, 12, 14],
        'Favorite_Subject': ['Math', 'Math', 'Chemistry']}

# Create a DataFrame
df = pd.DataFrame(data)

# Print the DataFrame
print("Initial DataFrame:\n", df, "\n")

# Access the 'Name' column
print("Names of Students:\n", df['Name'], "\n")

# Add a new student
df.loc[len(df)] = ['Alexsandra', 12, 'Math']
df.loc[len(df)] = ['Avia', 12, 'Math']
df.loc[len(df)] = ['Isaria', 14, 'Chemistry']
print("After Adding a New Student:\n", df, "\n")


# Add a new column 'Hobby'
df.loc['Hobby'] = ['Drawing', 'Making Bracelets', 'Track', 'Play Volleyball', 'Study', 'Read']
print("After Adding the 'Hobby' Column:\n", df, "\n")
#check Name column 
print("Name Column:\n", df['Name'],"\n")
save DataFrame as a CSV file 
df.to_csv('student_group.csv', index=False) 
index=False tells pandas not to include the row numbers (index) in the CSV file
print("DataFrame saved as 'student_group.csv'")
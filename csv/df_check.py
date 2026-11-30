import pandas as pd

# Load the CSV file into a DataFrame
df = pd.read_csv('PARS2608.csv')

# Display the number of rows and columns in the DataFrame
rows, columns = df.shape
print(f"Number of rows: {rows}")
print(f"Number of columns: {columns}")
import pandas as pd
import os

# sample dataframe
data = {
    "Name": ['Amit', 'Sara', 'John'],
    "Age": [25, 30,28],
    "City": ['Mumbai', 'Delhi', 'London']
}

df = pd.DataFrame(data)

# choose export filename
filename = "output.xlsx"

# export
df.to_csv(filename, index=False)

#print the aabsolute full path
full_path = os.path.abspath(filename)
print("File exported to:", full_path)



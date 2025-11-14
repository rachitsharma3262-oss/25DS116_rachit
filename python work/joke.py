import pandas as pd 
data = {
    'name': ['ritik', 'aman', 'priya','neha' ],
    'age': [21,23,20,22],
    'marks':[55,79,87,98]
}
df = pd.DataFrame(data)
print(df)
print(pd.__version__)
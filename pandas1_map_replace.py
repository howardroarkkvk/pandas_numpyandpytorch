import pandas as pd
import numpy as np
import os


path=r"E:\samples\machine learning"
file_path=os.path.join(path,"employees.csv")

df=pd.read_csv(file_path)
# print(df.shape)
# print(df.info())

df['name']=df['emp_name']+','+'Sir'+'.'
print(df)
def extract_name(text):
    return text.strip().split(',')[1].split('.')[0]+' '+text.strip().split(',')[0]
# map is used to work on each and every element of a column....
df['title']=df['name'].map(extract_name)

df['job_title_update']=df['job_title'].map({'Software Engineer':'AI Engineer','Sales Exec':'AI Exec'}).fillna('Other Jobs')
# replace helps to replace a particualr value with another value, it accepts dicts....
# df['salary_updated']=df['salary'].replace({65000:10000,58000:11000})
# map is much faster than replace
# map is used when we transform all the value in the column of a dataframe.
# replace only when some values are the be transformed...

df['salary_updated']=df['salary'].replace(65000,5800)
print(df)
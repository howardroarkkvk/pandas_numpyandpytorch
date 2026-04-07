# simple imputer is used to replace np.nan values with either mean values of all the remaining values of column
# median, constant or most_frequent
# fill_value is used when the strategy = 'constant'
# simple impute is applied on all the columns in the data frame at one go...
# it helps to replace null values in columns with numeric or categorical datra

from sklearn.impute import SimpleImputer,KNNImputer
import numpy as np
import pandas as pd

imputer=SimpleImputer(strategy='most_frequent',fill_value=1,add_indicator=True)
data = [[10,np.nan,34],
        [10,32,np.nan],
        [np.nan,10,34]]

X = [[1, 2, np.nan], [3, 4, 3], [np.nan, 6, 5], [8, 8, 7]]

# it does imputation column wise...
df=pd.DataFrame(X,columns=['one','two','three'])
print(df)
df_updated=imputer.fit_transform(df)
print(df_updated)

# arr=np.array(data)
# print(arr)
# updated_arr=imputer.fit_transform(arr)
# print(updated_arr)
# print(imputer.get_feature_names_out())
# print(imputer.statistics_)
# print(imputer.feature_names_in_)

knn_imputer=KNNImputer(n_neighbors=2)
df_knn_imputed=knn_imputer.fit_transform(df)
print(df_knn_imputed)
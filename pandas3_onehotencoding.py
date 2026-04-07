import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder

data = {
    'Employee id': [10, 20, 15, 25, 30],
    'Gender': ['M', 'F', 'F', 'M', 'F'],
    'Remarks': ['Good', 'Nice', 'Good', 'Great', 'Nice']
}

df=pd.DataFrame(data)
print(df.info())
cols=list(df.select_dtypes(include=['string','object']).columns)
print(cols)

# ohe=OneHotEncoder(sparse_output=False)
# df_ohe=ohe.fit_transform(df[cols])
# print(df_ohe)
# print(ohe.get_feature_names_out(cols))
# after_ohe_df=pd.DataFrame(df_ohe,columns=ohe.get_feature_names_out(cols))
# print(after_ohe_df)



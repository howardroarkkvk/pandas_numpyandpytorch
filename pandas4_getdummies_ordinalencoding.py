import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder ,OrdinalEncoder,TargetEncoder

data = ['Red', 'Blue', 'Green', 'Red',np.nan]

# get dummies in pandas works as one hot encoding algo
df=pd.DataFrame(data,columns=['color'])
print(df)
one_hot_encoded=pd.get_dummies(df['color'],dummy_na=True,prefix='col_')
print(one_hot_encoded)
# unintentionally order is given to colors....
le=LabelEncoder()
df['ordinal_encoded_color']=le.fit_transform(df['color'])
print(df)

# ordinal encoding , where order matter, we can define the order with in categories and same order is assigned to the values
oe=OrdinalEncoder(categories=[['Red','Blue','Green',np.nan]])
df['oe_color']=oe.fit_transform(df[['color']])
print(df)


# target encoding, this is based on the target value....
# df['Target']=[1,0,1,1,0]
# print(df)
# df['color']=df['color'].fillna('purple')
# te=TargetEncoder(cv=2)
# df['te_color']=te.fit_transform(df[['color']],df[['Target']])
# print(df)

X = np.array([["dog"] * 20 + ["cat"] * 30 + ["snake"] * 38], dtype=object).T
print(X)
y = [90.3] * 5 + [80.1] * 15 + [20.4] * 5 + [20.1] * 25 + [21.2] * 8 + [49] * 30
print(y)
enc_auto = TargetEncoder(smooth="auto")
X_trans = enc_auto.fit_transform(X, y)
print(X_trans)
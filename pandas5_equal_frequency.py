import numpy as np
import pandas as pd
from sklearn.preprocessing import KBinsDiscretizer
# equal frequency binning

def equifreq(arr1,m):
    # arr is the input array
    # m is the no. of bins
    a=len(arr1) # length of array
    n=int(a/m) # no. of elements in each bin
    bins=[]
    for i in range(0,m):
        # here each i value is a bin
        arr=[]
        for  j in range(i*n,(i+1)*n):
            if j>=a:
                break
            arr=arr+[arr1[j]]
        bins.append(arr)
    return bins


def equiwidth(arr1,m):
    a=len(arr1)
    w=int((max(arr1)-min(arr1))/m)
    min1=min(arr1)
    arr=[min1+w*i for i in range(m+1)] # 5,75,145,215 as m=3, 3+1 range should come....5 to75, 75 to 145 and 145 to 215
    print(arr)
    bins=[]
    for i in range(0,m):
        temp=[j for j in arr1 if j >=arr[i] and j<=arr[i+1]]
        bins.append(temp)

    return bins,arr


data=[5, 10, 11, 13, 15, 35, 50, 55, 72, 92, 204, 215]

data2=np.array(data).reshape(-1,1)
print(data2)
m=3
data1=[[5, 10, 11, 13], 
      [15, 35, 50, 55], 
      [72, 92, 204, 215]]

# print(equifreq(data,m))
# print(equiwidth(data,m))


kb=KBinsDiscretizer(n_bins=3,encode='ordinal',strategy='uniform')
x=kb.fit_transform(data2)
print(x)


df=pd.DataFrame(data,columns=['col1'])

# it does equi width bins....
print(df)
labels=['one','two','three']
df_bins=pd.cut(df['col1'],bins=3,labels=labels)
print(df_bins)

# it does equi frequency bins....
df_qbins=pd.qcut(df['col1'],q=3,labels=labels)
print(df_qbins)

# it does equiwidth bins...
df_vbins=df['col1'].value_counts(bins=3)
print(df_vbins)

# this is using numpy array...
labels_np=np.array([5,75,145,220])
np_binning=np.digitize(np.array(data),bins=labels_np)
print(data)
print(np_binning)


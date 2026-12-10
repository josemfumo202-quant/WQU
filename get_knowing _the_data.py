from IPython.display import VimeoVideo

# Bigger video
VimeoVideo("1169843858", h="3298dbabb7", width=700, height=450) 

# Define the path to our data file
path_1 = "./data/mexico-real-estate-1.csv"

# Print it to verify
print(f'We will load data from: "{path_1}"')

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
(
    pd.read_csv(path_1)
    .head()
    #.shape
    #.info()
)

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
(
    pd.read_csv(path_1)
    .info()
)

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
(
    pd.read_csv(path_1)
    .dtypes
)

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
pd.read_csv(path_1).isnull().sum()

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
df1=pd.read_csv(path_1)
df1=df1.dropna()
df1.info()


import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
df1=pd.read_csv(path_1)
df1=df1.dropna()
df1.info()
df1.iloc[0]#ioinaleta details za row moja moja

# Step 2: The Complete Chain
(
    pd.read_csv(path_1)
    # 1. Drop rows with missing critical data
    .dropna()
    
    # 2. Create clean numeric columns using `.assign()`
    # We use 'lambda x' to refer to the data at this specific step in the chain
    # We overwrite 'price_usd' by accessing the current df (x in our lambda function) and cleaning the string
    .assign(
        price_usd = lambda x: x["price_usd"]
                          .str.replace("$", "", regex=False)
                          .str.replace(",", "", regex=False)
                          .astype(float)
    )
)

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
(
    pd.read_csv(path_1)
    .dropna()    
    .assign(
        price_usd= lambda x: x["price_usd"]
                            .str.replace("$","",regex=False)
                            .str.replace(",","",regex=False)
                            .astype(float)
    )
    .isnull().sum()#.sum()
    #.info()
)

# Define the path to our data file
import pandas as pd
path_2 ="./data/mexico-real-estate-2.csv"
(
    pd.read_csv(path_2)
    .head()
)

# Define the path to our data file
path_3 ="./data/mexico-real-estate-3.csv"
(
    pd.read_csv(path_3)
    .head()
)

import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
df1=(
    pd.read_csv(path_1)
    .dropna()
    .assign(price_usd=lambda x: x["price_usd"]
                       .str.replace("$","",regex=False)
                       .str.replace(",","",regex=False)
                       .astype(float)
           )
)
print(f"type data:{type.df1}")
#print(f"data shape:{df1.shape}")
df1.head()

import pandas as pd
path_2="./data/mexico-real-estate-2.csv"
df2=(
    pd.read_csv(path_2)
    .assign(price_usd= lambda x: x["price_mxn"].div(19))
    .drop(columns=["price_mxn"])
    .dropna()
)
print(f"type data: {type(df2)}") 
#print(f"data shape: {df2.shape}")
print(df2.head())

df2.columns.tolist()
df1.columns.tolist()

path_3="./data/mexico-real-estate-3.csv"
df3=(
    pd.read_csv(path_3)
)
df3.head()
#kutenganisha columns
df3=(
    pd.read_csv(path_3)
    ["lat-lon"]
    .str.split(",", expand=True)
)
df3.head()

import pandas as pd
path_3="./data/mexico-real-estate-3.csv"
df3=(
    pd.read_csv(path_3)
)
df3.head()

df3=(
    pd.read_csv(path_3)
    .dropna()
    .assign(
        lat=lambda x: x["lat-lon"]
            .str.split(",",expand=True)[0]
            .astype(float),
        lon=lambda x: x["lat-lon"]
            .str.split(",",expand=True)[1]
            .astype(float),
        state=lambda x: x["place_with_parent_names"]
             .str.split("|",expand=True)[2]
        )
    .drop(columns=["place_with_parent_names", "lat-lon"])
)
print(f"df3 type: {type(df3)}")
print(f"df3 shapes:{df3.shape}")
df3.head()

#NEW SUMMARY ARRANGED CODES
import pandas as pd
path_1="./data/mexico-real-estate-1.csv"
df1=(
    pd.read_csv(path_1)
    .dropna()
    .assign(price_usd=lambda x: x["price_usd"]
                       .str.replace("$","",regex=False)
                       .str.replace(",","",regex=False)
                       .astype(float)
           )
)
print(f"type data:{type(df1)}")
#print(f"data shape:{df1.shape}")
df1.head()

import pandas as pd
path_2="./data/mexico-real-estate-2.csv"
df2=(
    pd.read_csv(path_2)
    .assign(price_usd= lambda x: x["price_mxn"].div(19))
    .drop(columns=["price_mxn"])
    .dropna()
)
print(f"type data: {type(df2)}") 
#print(f"data shape: {df2.shape}")
df2.head()

df1.columns.tolist()
df2.columns.tolist()
df3.columns.tolist()

columns_match=set(df1)==set(df2)==set(df3)
if columns_match:
    print("☑️ all df have same columns")
else:
    print("✖️ column mismatch detected")
    print(f"df1 vs df2 {set(df1.columns) ^ set(df2.columns)}")
    print(f"df2 vs df3 {set(df2.columns) ^ set(df3.columns)}")

    df=pd.concat([df1,df2,df3],ignore_index=True)
print(f"combined shape: {df.shape}")
df.head()
df.isnull().sum()
df.loc[0]

df.to_csv("./data/mexico-real-estate-combined-clean.csv", index=False)

summary=df[["price_usd", "area_m2"]].describe()
pd.options.display.float_format='{:,.2f}'.format
summary
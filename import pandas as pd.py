import pandas as pd
s = pd.Series([82,78,95], index = ["Asha","Ravi","meena"])
print(s)
print(s[s>70])
print(s.max(), s.idxmax())

#DataFrame
data = {"Name":["Asha","ravi","Meena","Kiran","Sita"],
        "Dept":["MCA","MBA","MCA","MBA","MCA"],
        "Marks":[82,67,91,74,59]
        }
df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.head(2))
print(df["Marks"].describe())


print(df[["Name" , "Marks"]]. head(2))
print(df.loc[1,"Name"])
print(df.iloc[0:1 , 0:2])

#Filtering 
print(df[df["Marks"]>70])
print(df[(df["Dept"]=="MCA")& (df["Marks"]>70)])

#Adding,changing and deleting data
df["pass"] = df["Marks"]>=60
df["Bonus"] = df["Marks"]+5
print(df.tail(3))
df=df.drop(columns=["Bonus"])
df.loc[5]=["Lalitha","mca", 88 , True]
print(df.tail(3))



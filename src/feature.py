def encode_feature(df):
    df = df.copy()
#Convert text columns into categories that can become numbers later:
    df["sex"] = df["sex"].astype("category")
    df["embarked"] = df["embarked"].astype("category")

#Or map directly to numbers:
    df["sex_encoded"] = df["sex"].map({"male": 1, "female": 0})
    df["embark_encoded"] = df["embarked"].map({"S": 0, "C": 1, "Q": 2})
    return df

def create_feature(df):
    df = df.copy()
#Add useful new columns that help ML models later:
    df["family_size"] = df["sibsp"] + df["parch"]
    df["is_alone"] = df["alone"].astype(int)
    return df

def get_X_y(df):
    X = df [["age", "fare", "sex_encoded", "embark_encoded", "family_size"]].values
    y = df ["survived"].values 
    return X,y
def clean_data(df):
    df = df.copy()

    # Handle missing ages
    df["age"] = df["age"].fillna(df["age"].median())

    # Drop sparse columns
    df = df.drop(columns=["deck"])

    return df

from src.data_loader import load_data, load_clean_data
from src.datacleaning import clean_data
from src.feature import encode_feature, create_feature, get_X_y
from src.config import DATA_PROCESSED_PATH
from src.visualization import plot_survival_distribution, plot_class_survival, plot_number_of_passanger, plot_survival_by_gender, plot_survival_fare
df = load_data()

# (Optional EDA prints – learning phase only)
print(df.head())
print(df.info())
print(df.describe(include="all"))

df = clean_data(df)

df = encode_feature(df)
df = create_feature(df)
X, y, = get_X_y(df)

df.to_csv(DATA_PROCESSED_PATH, index=False)

#Calling the plot from data Loader
df = load_clean_data()

#Visualization of plots
plot_survival_distribution(df)

plot_class_survival(df)
plot_number_of_passanger(df)
plot_survival_by_gender(df)
plot_survival_fare(df)





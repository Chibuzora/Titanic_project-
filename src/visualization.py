import matplotlib.pyplot as plt
import os
from src.config import FIGURES_DIR

os.makedirs(FIGURES_DIR, exist_ok=True)

def plot_survival_distribution(df, show=False):
    count= df["survived"].value_counts()

    plt.figure()
    plt.bar(count.index, count.values)
    plt.xlabel("Survived (0 = No, 1 = Yes)")
    plt.ylabel("Number of Passengers")
    plt.title("Survival Distribution")
    
    File_Path = os.path.join(FIGURES_DIR, "survival_visualization.png")
    plt.savefig(File_Path, dpi=300, bbox_inches="tight")
    if show:
        plt.show()
    plt.close()

    #for Survival Rate by Passenger Class Did social class matter?
def plot_survival_by_gender(df, show=False):
    survival_rate = df.groupby("sex")["survived"].mean()

    plt.figure()
    plt.bar(survival_rate.index, survival_rate.values)
    plt.xlabel("Gender")
    plt.ylabel("Survival Rate")
    plt.title("Survival Rate by Gender")

    filepath = os.path.join(FIGURES_DIR, "survival_by_gender.png")
    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    
    plt.close()

    #for Survival Rate by Passenger Class Did social class matter?
def plot_class_survival(df, show = False):
    class_survival = df.groupby("pclass")["survived"].mean()

    plt.figure()
    plt.bar(class_survival.index, class_survival.values)
    plt.xlabel("Passenger Class")
    plt.ylabel("Survival Rate")
    plt.title("Survival Rate by Passenger Class")

    filepath = os.path.join(FIGURES_DIR, "class_survial.png")
    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    plt.close()

    #Age Distribution What does the age distribution look like?
def plot_number_of_passanger(df, show=False):
    plt.figure()
    plt.hist(df["age"], bins=20)
    plt.xlabel("Age")
    plt.ylabel("Number of Passengers")
    plt.title("Age Distribution")

    filepath = os.path.join(FIGURES_DIR, "number_of_passenger.png")
    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    plt.close()

    #Fare Distribution Did paying more increase survival chances?
def plot_survival_fare(df, show=False):
    plt.figure()
    plt.scatter(df["fare"], df["survived"])
    plt.xlabel("Fare")
    plt.ylabel("Survived (0/1)")
    plt.title("Fare vs Survival")

    filepath = os.path.join(FIGURES_DIR, "survival_fare.png")
    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    plt.close()
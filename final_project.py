"""
Ava Trento
DS 2001 - Final Project
8 November 2022
"""

FILENAME = "user_behavior_dataset.csv"

COLOR_CYCLE = ["lightskyblue", "skyblue", "deepskyblue"]

OS = "Operating System"
OS_COL = 2
APP_USAGE = "App Usage Time (min/day)"
APP_USAGE_COL = 3
SCREEN_TIME = "Screen On Time (hours/day)"
SCREEN_COL = 4
BATTERY = "Battery Drain (mAh/day)"
BATTERY_COL = 5
NUM_APPS = "Number of Apps Installed"
NUM_APPS_COL = 6
DATA_USAGE = "Data Usage (MB/day)"
DATA_USAGE_COL = 7
AGE = "Age"
AGE_COL = 8
GENDER = "Gender"
GENDER_COL = 9

import pandas as pd
import csv
import matplotlib.pyplot as plt

def read_to_2D_ls(filename):
    """
        Function: read_file
        Parameters: filename: (string) for a CSV file
        Returns: 2D list of strings
        Does: Reads every line of the file, except the header, and stores
        them in a 2D list which is returned at the end
    """
    data = []
    with open(filename) as csvfile:
        reader = csv.reader(csvfile, delimiter = ",")
        next(reader)
        for row in reader:
            data.append(row)
    return data

def read_to_dataframe(filename):
    """
        Function: read_to_dataframe
        Parameter: str name of file
        Return: dataframe of strings
        Does: Reads a csv file and returns the data as a dataframe
    """
    df = pd.read_csv(filename)
    return df

def split_by_col(data, col, target):
    ls = []
    for row in data:
        if row[col] == target:
            ls.append(row)
    return ls

def read_file_as_list_of_dicts(filename):
    """
        Reads the given file as a list of dictionaries, using
        the first row of headers as key names
        :param filename: string location of file
        :return: list of dicts mapping strings to strings
    """
    data = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # each row is pre-processed as a dictionary
            data.append(row)
    # return the data!
    return data

def split_by_col2(data, col, target):
    """
        Function: split_by_col
        Parameters: data: 2D list
                    col: int column number
                    target: str target value in given col
        Return: 2D list split by target parameter
        Does: Reads the original 2D list, and splits it into a smaller 2D list,
        made of up rows (lists) containing the target parameter
    """
    ls = []
    for row in data:
        if row[col] == target:
            ls.append(row)
    return ls

def create_scatterplot(ls1, ls2, col1, col2, label1, label2, xlabel, ylabel, title, figname):
    """
        Function: create_scatterplot
        Parameters:
                    ls1: 2D list
                    ls2: 2D list
                    col1: int column number
                    col2: int column number
                    label1: str label for first demographic on plot
                    label2: str label for second demographic on plot
                    xlabel: str label for x-axis
                    ylabel: str-label for y-axis
                    title: str title for scatterplot
        Return: nothing
        Does: creates a scatterplot comparing the values from the given columns, separated by
        a demographic that ls1 and ls2 were initially split by
    """
    xs1 = []
    for row in ls1:
        xs1.append(float(row[col1]))

    xs2 = []
    for row in ls2:
        xs2.append(float(row[col1]))

    ys1 = []
    for row in ls1:
        ys1.append(float(row[col2]))

    ys2 = []
    for row in ls2:
        ys2.append(float(row[col2]))

    plt.scatter(xs1, ys1, label = label1)
    plt.scatter(xs2, ys2, label = label2)

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.savefig(figname)
    plt.show()

def main():
    data = read_to_2D_ls(FILENAME)

    ls_dct = read_file_as_list_of_dicts(FILENAME)

    df = read_to_dataframe(FILENAME)

    female = split_by_col(data, GENDER_COL, "Female")
    print("female:", female)
    male = split_by_col(data, GENDER_COL, "Male")
    print("male:", male)

    android = split_by_col(data, OS_COL, "Android")
    ios = split_by_col(data, OS_COL, "iOS")

    create_scatterplot(female, male, AGE_COL, SCREEN_COL, "Female", "Male", AGE, SCREEN_TIME,
                                "Screen Time Based on Age Split by Gender", "screen_battery_OS.png")
    create_scatterplot(android, ios, SCREEN_COL, BATTERY_COL, "Android", "iOS", SCREEN_TIME, BATTERY,
                "Battery Drain Based on Screen Time split by Operating System", "age_screen_gender.png")

main()

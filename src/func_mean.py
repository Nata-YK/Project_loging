import pandas as pd
import pandas as openpyxl

pd_file = pd.read_excel('../news/winemag-data-130k-v2.xlsx')
print(pd_file.head())

def func_maen (points):
    return sum(points) / len(points)


if __name__ == '__main__':

    print(pd_file['points'].apply(lambda x: func_maen([x])))
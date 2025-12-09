import json

import pandas as pd



def groupby_gender(data_file,column):
    """
    Функция, которая принимает на вход DataFrame из датасета titanic.csv
.   Функция должна вычислить средний возраст мужчин и женщин отдельно и вернуть результат в виде словаря в формате JSON.
    """
    #print_data = (data_file['Name'],['Sex'],['Age'])
    sort_age = data_file.groupby(column).Age.mean()
    json_data = json.dumps(dict(sort_age))
    return json_data, #print_data

def groupby_women_men(data_file):
    """
    Функция, которая должна отфильтровать DataFrame, чтобы в нем остались только мужчины старше 50 лет
    или женщины младше 30 лет. Функция должна вернуть отфильтрованный DataFrame в формате JSON.
    """
    data_file_men = data_file.loc[((data_file.Sex == 'male') & (data_file.Age > 50))]
    data_file_women = data_file.loc[((data_file.Sex == 'female') & (data_file.Age < 30))]
    # Преобразование DataFrame в JSON
    combined_data = pd.concat([data_file_women, data_file_men])
    json_result = combined_data.to_json(orient='records', indent=4)

    return json_result

def average_cost_ticket(data_file):
    """
    Функция, которая вычисляет среднюю стоимость билета на пассажира для каждого класса.
    Функция принимает датафрейм и должна вернуть результат в виде словаря в формате JSON.
    """
    sort_pclass = data_file.groupby('Pclass').Fare.mean()
    json_sort_pclass = json.dumps(dict(sort_pclass))
    return json_sort_pclass

if __name__ == '__main__':

    titanic_f = pd.read_csv('../news/titanic.csv')
    print(groupby_gender(titanic_f,'Sex'))
    print(average_cost_ticket(titanic_f))
    print(groupby_women_men(titanic_f))

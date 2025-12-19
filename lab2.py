import pandas as pd
import matplotlib.pyplot as plt
import requests
from io import StringIO

try:
    url = "https://raw.githubusercontent.com/dm-fedorov/python_basic/master/data/opendata.stat"
    response = requests.get(url)
    data = pd.read_csv(StringIO(response.text), sep=',', encoding='utf-8')

    filtered_data = data[
        (data.iloc[:, 0].astype(str).str.contains('Средняя пенсия', case=False, na=False)) &
        (data.iloc[:, 1].astype(str).str.contains('Забайкальский край', case=False, na=False)) &
        (data.iloc[:, 2].astype(str).str.contains('2018', na=False))
        ]

    if len(filtered_data) == 0:
        raise ValueError("Данные по Забайкальскому краю за 2018 год не найдены")

    pensions = []
    for i in range(len(filtered_data)):
        try:
            value = filtered_data.iloc[i, 3]
            pensions.append(float(value))
        except:
            pass

    if len(pensions) == 0:
        raise ValueError("Не найдены числовые данные о пенсиях")

    avg_pension = sum(pensions) / len(pensions)
    print(f"Средняя пенсия в Забайкальском крае за 2018 год: {avg_pension:.2f} рублей")

    months = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн',
              'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек'][:len(pensions)]

    plt.figure(figsize=(10, 5))
    plt.plot(months, pensions, marker='o', linewidth=2)
    plt.title('Изменение пенсии в Забайкальском крае за 2018 год')
    plt.xlabel('Месяц')
    plt.ylabel('Пенсия, руб.')
    plt.grid(True, alpha=0.3)

    for i, value in enumerate(pensions):
        plt.text(i, value, f'{value:.0f}', ha='center', va='bottom')

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"Ошибка: {e}")

import csv


def analyz(filename):
    viruchka = 0
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            read = csv.DictReader(file)
            if not read.fieldnames:
                raise ValueError('Пустой файл')
            print('Товар' + '  |  ' + 'Колво' + '  |  ' + 'Цена' + '  |  ' + 'Cтоимость')
            for row in read:
                try:
                    item = row['Товар']
                    count = int(row['Количество'])
                    price = int(row['Цена_за_единицу'])
                    cost = count*price
                    viruchka += cost
                    print(item + '  |  ' + str(count) + '  |  ' + str(price) + '  |  ' + str(cost))
                except ValueError as e:
                    print('Ошибка в числовых значениях')
        print('Полная выручка:'+str(viruchka))
    except FileNotFoundError as e:
        print('Not found')

analyz('sales.csv')
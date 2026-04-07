import json
import csv
from datetime import datetime

def log_action(message):
    log_file = "converter_log.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    try:
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
    except Exception as e:
        print(f"ошибка логирования((: {e}")


def validate_json_data(data):
    if not isinstance(data, list):
        return False, "JSON должен содержать список объектов!!"
    if len(data) > 0 and not isinstance(data[0], dict):
        return False, "Элементы JSON должны быть объектами."
    return True, "OK"


def validate_csv_data(data):
    if not data:
        return True, "OK"
    header_len = len(data[0])
    for i, row in enumerate(data):
        if len(row) != header_len:
            return False, f"Ошибка в строке {i + 2}."
    return True, "OK"


def validate_data(data, format_type):
    if format_type == "json":
        return validate_json_data(data)
    elif format_type == "csv":
        return validate_csv_data(data)
    elif format_type == "txt":
        return validate_csv_data(data)
    return False, "Неизвестный формат для валтдации."


def read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        log_action(f"Успешно прочитан: {path}")
        return data, None
    except FileNotFoundError:
        return None, "Файл не найден."
    except json.JSONDecodeError:
        return None, "Некорректный формат."
    except Exception as e:
        return None, str(e)


def read_csv(path):
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            data = list(reader)
        log_action(f"Успешно прочитан: {path}")
        return data, None
    except FileNotFoundError:
        return None, "Файл не найден."
    except Exception as e:
        return None, str(e)


def read_txt(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        data = []
        for line in lines:
            row = line.strip().split("\t")
            data.append(row)
        log_action(f"Успешно прочитан: {path}")
        return data, None
    except FileNotFoundError:
        return None, "Файл не найден."
    except Exception as e:
        return None, str(e)


def write_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        log_action(f"Успешно записан: {path}")
        return True, None
    except Exception as e:
        return False, str(e)


def write_csv(path, data):
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(data)
        log_action(f"Успешно записан: {path}")
        return True, None
    except Exception as e:
        return False, str(e)


def write_txt(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            for row in data:
                f.write("\t".join(row) + "\n")
        log_action(f"Успешно записан: {path}")
        return True, None
    except Exception as e:
        return False, str(e)

def get_format_choice(prompt):
    print(prompt)
    print("1. json")
    print("2. csv")
    print("3. txt (через табуляцию)")
    choice = input("Введите номер формата: ")
    if choice == "1":
        return "json"
    elif choice == "2":
        return "csv"
    elif choice == "3":
        return "txt"
    else:
        return None


def get_file_path(prompt):
    path = input(prompt)
    return path.strip()


def read_file_by_format(format_type, path):
    if format_type == "json":
        return read_json(path)
    elif format_type == "csv":
        return read_csv(path)
    elif format_type == "txt":
        return read_txt(path)
    return None, "Неизвестный формат чтения."


def write_file_by_format(format_type, path, data):
    if format_type == "json":
        return write_json(path, data)
    elif format_type == "csv":
        return write_csv(path, data)
    elif format_type == "txt":
        return write_txt(path, data)
    return False, "Неизвестный формат запсти."


def adapt_data_for_format(data, source_fmt, dest_fmt):
    if source_fmt == "json" and dest_fmt in ["csv", "txt"]:
        if not data:
            return []
        headers = list(data[0].keys())
        result = [headers]
        for item in data:
            row = [str(item.get(h, "")) for h in headers]
            result.append(row)
        return result

    elif source_fmt in ["csv", "txt"] and dest_fmt == "json":
        if not data:
            return []
        headers = data[0]
        result = []
        for row in data[1:]:
            obj = {}
            for i, h in enumerate(headers):
                if i < len(row):
                    obj[h] = row[i]
                else:
                    obj[h] = ""
            result.append(obj)
        return result
    return data


def convert_process():
    src_fmt = get_format_choice("Выберите  исходный формат:")
    if not src_fmt:
        print("Неверный выбор формата.")
        log_action("Ошибка: Неверный выбор исходного формата.")
        return
    dest_fmt = get_format_choice("Выберите формат, который вам нужен:")
    if not dest_fmt:
        print("Неверный выбор формата.")
        log_action("Ошибка: Неверный выбор целевого формата.")
        return
    if src_fmt == dest_fmt:
        print("Форматы совпадают, конвертация не нужна.")
        log_action("Отмена: форматы совпадают.")
        return
    src_path = get_file_path("Ауть к исходному файлу ")
    dest_path = get_file_path("Путь для сохранения результат: ")
    data, error = read_file_by_format(src_fmt, src_path)
    if error:
        print(f"Ошибка чтения: {error}")
        log_action(f"Ошибка чтения: {error}")
        return
    is_valid, msg = validate_data(data, src_fmt)
    if not is_valid:
        print(f"Ошибка валидации исходных данных: {msg}")
        log_action(f"Ошибка валидации исходных данных: {msg}")
        return
    adapted_data = adapt_data_for_format(data, src_fmt, dest_fmt)
    is_valid, msg = validate_data(adapted_data, dest_fmt)
    if not is_valid:
        print(f"Ошибка валидации перед записью: {msg}")
        log_action(f"Ошибка валидации перед записью: {msg}")
        return
    success, error = write_file_by_format(dest_fmt, dest_path, adapted_data)
    if success:
        print(f"Конвертация завернена!!")
        log_action(f"Успех: файл сохранен в {dest_path}")
    else:
        print(f"Ошибка записи: {error}")
        log_action(f"Ошибка записи: {error}")


def main():
    try:
        convert_process()
    except KeyboardInterrupt:
        print("\nРабота прервана пользователем.")
        log_action("Работа прервана пользователем.")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        log_action(f"Непредвиденная ошибка: {str(e)}")


main()
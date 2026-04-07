import string

def analyze_text_file(input_filename, output_filename):
    lines_count = 0
    words_count = 0
    chars_count = 0
    word_freq = {}
    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            content = file.read()
            chars_count = len(content)
            lines = content.splitlines()
            lines_count = len(lines)
            for line in lines:
                translator = str.maketrans('', '', string.punctuation)
                clean_line = line.translate(translator)
                words = clean_line.split()
                words = [word for word in words if word != '—']
                for word in words:
                    word = word.lower()
                    if word:
                        words_count += 1
                        if word in word_freq:
                            word_freq[word] += 1
                        else:
                            word_freq[word] = 1
    except FileNotFoundError:
        print(f"Файл '{input_filename}' не найднн.")
        return
    except PermissionError:
        print(f"Нет прав для чтения файла '{input_filename}'.")
        return
    except Exception as e:
        print(f"Произошла непредвиденная ошибка при чтении: {e}")
        return
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    top_5_words = sorted_words[:5]
    try:
        with open(output_filename, 'w', encoding='utf-8') as report_file:
            report_file.write(f"Пуь к файлу: {input_filename}\n")
            report_file.write(f"Всего строк: {lines_count}\n")
            report_file.write(f"Всего слов:{words_count}\n")
            report_file.write(f"Всего символов: {chars_count}\n\n")

            report_file.write("Частые слова:\n")
            if top_5_words:
                for i, (word, count) in enumerate(top_5_words, 1):
                    report_file.write(f"{i}. '{word}' — {count} раз(а)\n")
            else:
                report_file.write("Слов для анализа не найдено.\n")
    except PermissionError:
        print(f"Нет прав для записи файла '{output_filename}'.")
    except Exception as e:
        print(f"Произошла ошибка при записи отчета: {e}")


input_file = str(input('Путь к файлу:'))
output_file = "analysis_report.txt"
analyze_text_file(input_file, output_file)
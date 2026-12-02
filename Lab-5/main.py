import csv
import re


def task1(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('File not found')
        return

    words_starting_with_s = re.findall(r'\b[сС][а-яёА-ЯЁ]*\b', text)
    words_after_and_the = re.findall(r'\bи\s+([а-яё]+)\b', text, flags=re.IGNORECASE)

    print(len(words_starting_with_s))
    print(len(words_after_and_the))


def task2(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('File not found')
        return

    font_patterns = re.findall(r'font-family\s*:\s*["\']?([^;"\']+)', text, flags=re.IGNORECASE)
    unique_fonts = sorted(set(font.strip() for font in font_patterns))

    print(len(unique_fonts))
    for font in unique_fonts:
        print(font)


def task3(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('File not found')
        return

    ids = re.findall(r'(?<![\w-])(?:[1-9]\d?|1\d\d|2[0-4]\d|250)(?![\w-])', text)
    surnames = re.findall(r'\b[A-Z][a-z]+\b', text)
    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', text)
    dates = re.findall(r'\b\d{4}-\d{2}-\d{2}\b', text)
    websites = re.findall(r'https?://[^\s<>"]+', text)

    print(len(ids))
    print(len(surnames))
    print(len(emails))
    print(len(dates))
    print(len(websites))

    rows = zip(ids, surnames, emails, dates, websites)

    with open('task3.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Surname', 'Email', 'Date', 'Website'])
        writer.writerows(rows)

    print('Done')


def task4(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('File not found')
        return

    dates = re.findall(r'(?<![A-Za-z0-9])\d{1,4}[-/.]\d{1,4}[-/.]\d{1,4}(?![A-Za-z0-9])', text)
    filenames = re.findall(r'(?<![A-Za-z0-9_-])[A-Za-z0-9_-]+\.[A-Za-z]{2,}(?![A-Za-z0-9])', text)
    phones = re.findall(r'(?<![A-Za-z0-9])\+?\d(?:[\s()-]*\d){6,14}(?![A-Za-z0-9])', text)

    for i in dates[:5]:
        print(i)
    for i in filenames[:5]:
        print(i)
    for i in phones[:5]:
        print(i)


def main():
    task1('task1-ru.txt')
    task2('task2.html')
    task3('task3.txt')
    task4('task_add.txt')


if __name__ == '__main__':
    main()

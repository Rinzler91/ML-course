"""Создаёт блокнот «Песочница» для web-версии: свой код без обязательных заданий."""
import os
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell

ROOT = '/home/user/course'
OUT = os.path.join(ROOT, 'web', 'contents', 'Песочница.ipynb')

cells = [
    new_markdown_cell(
        "# Песочница\n\n"
        "Это место, где можно писать свой код. Здесь нет правильного или неправильного результата: "
        "пробуй, ошибайся, смотри, что получилось.\n\n"
        "**Как запускать ячейку:** выбери ячейку и нажми **Shift + Enter** "
        "(или кнопку ▶ наверху). Результат появится под ячейкой.\n\n"
        "**Если всё сломалось:** открой новый блокнот через меню **File → New → Notebook** "
        "и начни заново. Вставлять код из уроков можно в любой момент."
    ),
    new_markdown_cell(
        "## Данные для эксперимента\n\n"
        "Ниже загружается таблица с чеками из ресторана: сумма счёта, чаевые, кто платил, "
        "курил ли, в какой день и сколько было гостей. Запусти ячейку, чтобы её увидеть."
    ),
    new_code_cell(
        "import pandas as pd\n\n"
        "tips = pd.read_csv('data/tips.csv')\n"
        "tips.head()"
    ),
    new_markdown_cell("## Задача 1\n\nСколько всего строк (чеков) в таблице? Напиши код, который это покажет."),
    new_code_cell(""),
    new_markdown_cell("## Задача 2\n\nКакой средний счёт (`total_bill`)? Найди его и запиши число словами под ячейкой."),
    new_code_cell(""),
    new_markdown_cell(
        "## Задача 3\n\n"
        "Сравни, сколько в среднем оставляют чаевых курящие и некурящие (столбец `smoker`). "
        "Какой вывод ты можешь сделать из результата? Насколько ты в нём уверен и почему?"
    ),
    new_code_cell(""),
    new_markdown_cell("## Свой эксперимент\n\nСпроси у таблицы что-нибудь своё и попробуй найти ответ."),
    new_code_cell(""),
]

nb = new_notebook(cells=cells)
nb.metadata['kernelspec'] = {'display_name': 'Python (Pyodide)', 'language': 'python', 'name': 'python'}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
nbformat.write(nb, OUT)
print('ok:', OUT)

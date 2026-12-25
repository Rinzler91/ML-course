import nbformat as nbf
nb = nbf.v4.new_notebook(); cells=[]
import re
import sys
sys.path.insert(0, '/home/user/course/tools')
from nbhelper import esc_md
md=lambda t: cells.append(nbf.v4.new_markdown_cell(esc_md(t)))
code=lambda t: cells.append(nbf.v4.new_code_cell(t))
md("""# Урок 1.1. Решения и ожидаемые ответы

Сначала попробуй сам(а). Сверяйся здесь только после попытки.""")
code("""import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
data = sns.load_dataset('tips')
X = data[['total_bill']]
y = data['tip']
model = LinearRegression().fit(X, y)""")
md("## Упражнение 1. Счёт 50$\nОжидается примерно **6.2** — больше, чем для 30$. Чем больше счёт, тем больше модель предсказывает чаевых.")
code("""model.predict(pd.DataFrame({'total_bill': [50]}))""")
md("## Упражнение 2. Счёт 5$ и 200$\nДля 5$ ожидается около **1.45**. Для 200$ модель выдаст около **21.9**. Ответ для 200$ сомнителен: в данных счетов до ~50$, модель экстраполирует прямую за пределы известного. Это важная мысль для всего курса.")
code("""model.predict(pd.DataFrame({'total_bill': [5, 200]}))""")
md("## Упражнение 3\nОтвет личный: подставь свою сумму. Хороший признак понимания — ты объясняешь, почему цифра разумна или нет.")
md("## Упражнение 4. Три суммы\nОжидается примерно **[1.97, 3.02, 5.12]** для 10, 20 и 40$.")
code("""model.predict(pd.DataFrame({'total_bill': [10, 20, 40]}))""")
md("""## Ожидаемые ответы на вопросы самопроверки

1. `import` подключает готовый набор инструментов (библиотеку), чтобы им пользоваться.
2. `data[['total_bill']]` — таблица из одного столбца (нужна модели на входе). `data['tip']` — просто столбец чисел (ответ). Двойные скобки нужны, потому что модель ждёт таблицу.
3. «Подгони модель под примеры: входы X и правильные ответы y».
4. `model.predict(pd.DataFrame({'total_bill': [25]}))`.
5. Ответ личный. Допустимые варианты: как именно считаются коэффициенты (раскроем в 1.3 и в модуле 6), насколько модели можно доверять (модули 3 и 5).""")
nb['cells']=cells; nb['metadata']={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
nbf.write(nb, open('/home/user/course/Модуль_1/Урок_1.1_Решения.ipynb','w',encoding='utf-8'))

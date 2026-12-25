"""Готовит версию курса для браузера (JupyterLite).

Берёт ноутбуки из Модуль_N/ (версия для Colab не меняется), заменяет загрузку
данных из интернета на локальные CSV из папки web/data/ и кладёт результат в web/contents/.
"""
import json, re, shutil, glob, os
import nbformat

ROOT = '/home/user/course'
OUT = os.path.join(ROOT, 'web', 'contents')

SCATTER_OLD = "sns.scatterplot(data=p, x='bill_length_mm', y='flipper_length_mm', hue='species')"
SCATTER_NEW = ("for sp, g in p.groupby('species'):\n"
               "    plt.scatter(g['bill_length_mm'], g['flipper_length_mm'], label=sp)\n"
               "plt.legend()")


DTYPES = json.load(open(os.path.join(ROOT, 'web', 'data', 'dtypes.json'), encoding='utf-8'))


def load_expr(name):
    """Чтение CSV, которое даёт те же типы колонок, что seaborn.load_dataset."""
    cols = DTYPES.get(name, {})
    if not cols:
        return f"pd.read_csv('../data/{name}.csv')"
    items = ', '.join(
        f"{col!r}: pd.CategoricalDtype({cats!r})" for col, cats in cols.items())
    return f"pd.read_csv('../data/{name}.csv', dtype={{{items}}})"


def dedupe_imports(src):
    """Убирает повторы одинаковых строк import подряд (ошибка в исходнике урока 1.1)."""
    out, prev = [], None
    for line in src.split('\n'):
        if line.startswith('import ') and line == prev:
            continue
        out.append(line)
        prev = line if line.startswith('import ') else None
    return '\n'.join(out)


def transform(src):
    s = src
    s = re.sub(r"sns\.load_dataset\('(\w+)'\)", lambda m: load_expr(m.group(1)), s)
    s = s.replace("'https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data'",
                  "'../data/adult.data'")
    s = s.replace("fetch_california_housing(as_frame=True).frame",
                  "pd.read_csv('../data/california_housing.csv')")
    s = s.replace(SCATTER_OLD, SCATTER_NEW)
    s = s.replace("import seaborn as sns, pandas as pd", "import pandas as pd")
    s = s.replace("import pandas as pd, seaborn as sns", "import pandas as pd")
    s = s.replace("import seaborn as sns\n", "import pandas as pd\n")
    s = re.sub(r",\s*seaborn as sns", "", s)
    if 'sns.' not in s:
        s = re.sub(r"^import seaborn as sns\s*$", "", s, flags=re.M)
    if s != src and 'pd.read_csv' in s and not re.search(r'^import pandas as pd', s, re.M):
        s = 'import pandas as pd\n' + s
    return dedupe_imports(s)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, 'web', 'data'), os.path.join(OUT, 'data'))
    changed = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'Модуль_*', '*.ipynb'))):
        mod = os.path.basename(os.path.dirname(path))
        dst_dir = os.path.join(OUT, mod)
        os.makedirs(dst_dir, exist_ok=True)
        nb = nbformat.read(path, as_version=4)
        for cell in nb.cells:
            if cell.cell_type == 'code':
                new = transform(cell.source)
                if new != cell.source:
                    cell.source = new
                    changed += 1
        nbformat.write(nb, os.path.join(dst_dir, os.path.basename(path)))
    print('ok, изменено ячеек кода:', changed)


if __name__ == '__main__':
    main()

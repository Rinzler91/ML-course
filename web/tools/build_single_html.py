"""Собирает весь курс в один самодостаточный HTML-файл для просмотра без интернета и сервера.

Берёт ноутбуки из Модуль_N/ (версия для Colab), склеивает их в один ноутбук с оглавлением
и экспортирует в HTML через nbconvert. Картинки графиков встраиваются прямо в файл.
Код в HTML не выполняется: показываются уже сохранённые результаты.
"""
import glob, os, re
import nbformat as nbf
from nbconvert import HTMLExporter

ROOT = '/home/user/course'
OUT = os.path.join(ROOT, 'Курс_машинное_обучение.html')
TMP_NB = os.path.join(ROOT, 'web', 'combined_course.ipynb')


def anchor(name):
    return 'nb-' + re.sub(r'\W+', '-', name, flags=re.UNICODE).strip('-')


def main():
    files = sorted(glob.glob(os.path.join(ROOT, 'Модуль_*', '*.ipynb')))
    def order(p):
        mod = int(re.search(r'Модуль_(\d+)', p).group(1))
        name = os.path.splitext(os.path.basename(p))[0]
        m = re.match(r'Урок_(\d+)\.(\d+)', name)
        if m:
            return (mod, 0, int(m.group(1)), int(m.group(2)), name.endswith('Решения'))
        return (mod, 1, 0, 0, name.endswith('Решения'))  # мини-проект в конце модуля
    files = sorted(files, key=order)
    cells = []
    toc = ['# Курс «Машинное обучение с нуля»', '',
           'Это весь курс в одном файле. Открой его в браузере. Оглавление ниже: нажми на название.', '']
    current = None
    entries = []
    for path in files:
        mod = os.path.basename(os.path.dirname(path))
        if mod != current:
            current = mod
            toc.append('')
            toc.append(f'**{mod.replace("_", " ")}**')
            toc.append('')
        name = os.path.splitext(os.path.basename(path))[0]
        toc.append(f'- [{name.replace("_", " ")}](#{anchor(mod + "-" + name)})')
        entries.append((mod, name, path))
    cells.append(nbf.v4.new_markdown_cell('\n'.join(toc)))

    for mod, name, path in entries:
        nb = nbf.read(path, as_version=4)
        cells.append(nbf.v4.new_markdown_cell(
            f'<a id="{anchor(mod + "-" + name)}"></a>\n\n---\n\n## {mod.replace("_", " ")}: {name.replace("_", " ")}'))
        cells.extend(nb.cells)

    combined = nbf.v4.new_notebook()
    combined.cells = cells
    combined.metadata = {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                         'language_info': {'name': 'python'}}
    nbf.write(combined, TMP_NB)

    exporter = HTMLExporter(template_name='lab')
    body, _ = exporter.from_notebook_node(combined)
    body = body.replace('<title>Notebook</title>', '<title>Курс «Машинное обучение с нуля»</title>', 1)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(body)
    os.remove(TMP_NB)
    print('written', OUT, round(os.path.getsize(OUT) / 1e6, 1), 'MB', 'notebooks:', len(entries))


if __name__ == '__main__':
    main()

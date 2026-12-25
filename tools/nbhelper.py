import re
import nbformat as nbf


def esc_md(text):
    """Готовит текст markdown-ячейки.

    Знак доллара в прозе ломает отображение: Jupyter (MathJax) принимает две пары $ в одном
    абзаце за формулу, и текст между ними искажается. Поэтому вне `кода`:
    «5$» -> «5 долларов», а одиночный знак $ -> `$` (в обратных кавычках он не трогается).
    """
    parts = re.split(r'(`[^`]*`)', text)
    out = []
    for p in parts:
        if p.startswith('`'):
            out.append(p)
            continue
        p = re.sub(r'(\d)\s?\$', r'\1 долларов', p)
        p = p.replace('$', '`$`')
        out.append(p)
    return ''.join(out)


def build(path, cells):
    """cells: list of ('md'|'code', text)"""
    nb = nbf.v4.new_notebook()
    nb.cells = [nbf.v4.new_markdown_cell(esc_md(t)) if k == 'md' else nbf.v4.new_code_cell(t) for k, t in cells]
    nb.metadata = {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                   'language_info': {'name': 'python', 'version': '3.13'}}
    with open(path, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print('written', path)

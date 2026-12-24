import nbformat as nbf

def build(path, cells):
    """cells: list of ('md'|'code', text)"""
    nb = nbf.v4.new_notebook()
    nb.cells = [nbf.v4.new_markdown_cell(t) if k == 'md' else nbf.v4.new_code_cell(t) for k, t in cells]
    nb.metadata = {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                   'language_info': {'name': 'python', 'version': '3.13'}}
    with open(path, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print('written', path)

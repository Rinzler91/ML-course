"""Полная сборка сайта курса для GitHub Pages (папка docs/).

Шаги: подготовка ноутбуков → песочница → JupyterLite → своя главная страница.
Запуск: /tmp/jlvenv/bin/python3 web/tools/build_site.py  (из /home/user/course)
"""
import glob, html, os, re, shutil, subprocess, sys, urllib.parse

ROOT = '/home/user/course'
WEB = os.path.join(ROOT, 'web')
DOCS = os.path.join(ROOT, 'docs')
PY = sys.executable
JUPYTER = os.path.join(os.path.dirname(PY), 'jupyter')

MODULES = [
    ('Модуль_1', 'Первая модель', 24),
    ('Модуль_2', 'Данные: загрузка и чистка', 24),
    ('Модуль_3', 'Регрессия подробно', 18),
    ('Модуль_4', 'Классификация подробно', 24),
    ('Модуль_5', 'Честная оценка качества', 12),
    ('Модуль_6', 'Математика моделей', 18),
    ('Модуль_7', 'Деревья, ансамбли, кластеризация', 24),
    ('Модуль_8', 'Итоговый проект и обзор глубокого обучения', 13),
]


def run(cmd, cwd):
    print('>', ' '.join(cmd))
    subprocess.run(cmd, cwd=cwd, check=True)


def title_of(filename):
    name = os.path.splitext(filename)[0]
    name = name.replace('_', ' ')
    name = re.sub(r'^Урок (\d+\.\d+) ', r'Урок \1. ', name)
    name = re.sub(r'^Мини-проект (\d+)$', r'Мини-проект \1', name)
    return name


def lessons_for(mod_dir):
    files = sorted(os.listdir(os.path.join(WEB, 'contents', mod_dir)))
    main, sol = [], {}
    for f in files:
        if not f.endswith('.ipynb'):
            continue
        if f.endswith('_Решения.ipynb'):
            base = f.replace('_Решения.ipynb', '.ipynb')
            sol[base] = f
        else:
            main.append(f)
    return [(f, sol.get(f)) for f in main]


def link(mod_dir, f):
    return 'lab/index.html?path=' + urllib.parse.quote(f'{mod_dir}/{f}')


def build_landing():
    cards = []
    for mod_dir, name, hours in MODULES:
        num = mod_dir.split('_')[1]
        items = []
        for f, sol in lessons_for(mod_dir):
            t = html.escape(title_of(f))
            extra = ''
            if sol:
                extra = f' <a class="sol" href="{link(mod_dir, sol)}">решения</a>'
            items.append(f'<li><a href="{link(mod_dir, f)}">{t}</a>{extra}</li>')
        cards.append(f'''
      <section class="card">
        <div class="card-head"><span class="num">{num}</span>
          <div><h3>{html.escape(name)}</h3><p class="hours">≈ {hours} ч</p></div></div>
        <ul>{''.join(items)}</ul>
      </section>''')

    page = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Машинное обучение с нуля</title>
<style>
  :root {{ --ink:#1f2937; --muted:#6b7280; --accent:#2563eb; --soft:#eef4ff; --line:#e5e7eb; --warm:#fff7ed; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family: "Segoe UI", system-ui, -apple-system, Roboto, Arial, sans-serif;
         color:var(--ink); background:#fafbff; line-height:1.6; }}
  .wrap {{ max-width: 1040px; margin: 0 auto; padding: 0 20px; }}
  header.hero {{ background: linear-gradient(135deg,#2563eb 0%,#7c3aed 100%); color:#fff; padding: 64px 0 56px; }}
  .hero h1 {{ font-size: 40px; margin: 0 0 12px; line-height:1.2; }}
  .hero p.lead {{ font-size: 19px; max-width: 680px; margin: 0 0 28px; opacity:.95; }}
  .btns {{ display:flex; flex-wrap:wrap; gap:12px; }}
  .btn {{ display:inline-block; padding: 13px 22px; border-radius: 10px; text-decoration:none; font-weight:600; }}
  .btn-main {{ background:#fff; color:#2563eb; }}
  .btn-ghost {{ border:2px solid rgba(255,255,255,.7); color:#fff; }}
  .btn:hover {{ transform: translateY(-1px); }}
  .facts {{ display:flex; flex-wrap:wrap; gap:14px; margin-top: 30px; font-size: 15px; opacity:.95; }}
  .facts span {{ background: rgba(255,255,255,.16); padding: 6px 12px; border-radius: 999px; }}
  section.block {{ padding: 44px 0 8px; }}
  h2 {{ font-size: 26px; margin: 0 0 6px; }}
  .sub {{ color: var(--muted); margin: 0 0 22px; }}
  .steps {{ display:grid; grid-template-columns: repeat(auto-fit,minmax(220px,1fr)); gap:16px; }}
  .step {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:20px; }}
  .step .n {{ display:inline-flex; width:32px; height:32px; align-items:center; justify-content:center;
            border-radius:50%; background:var(--soft); color:var(--accent); margin-bottom:10px; }}
  .step h4 {{ margin: 0 0 6px; font-size: 17px; }}
  .step p {{ margin: 0; color: var(--muted); font-size: 15px; }}
  .playground {{ display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:16px;
                background: var(--warm); border:1px solid #fed7aa; border-radius:14px; padding:22px 24px; margin-top: 22px; }}
  .playground h3 {{ margin:0 0 4px; font-size:19px; }}
  .playground p {{ margin:0; color:#7c4a1a; }}
  .btn-warm {{ background:#ea580c; color:#fff; white-space:nowrap; }}
  .grid {{ display:grid; grid-template-columns: repeat(auto-fill,minmax(300px,1fr)); gap:18px; margin-top: 8px; }}
  .card {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:20px 22px; }}
  .card-head {{ display:flex; gap:14px; align-items:flex-start; margin-bottom: 8px; }}
  .num {{ flex:0 0 auto; width:40px; height:40px; border-radius:10px; background:var(--accent); color:#fff;
          display:flex; align-items:center; justify-content:center; font-weight:700; font-size:18px; }}
  .card h3 {{ margin: 0; font-size: 18px; line-height:1.3; }}
  .hours {{ margin: 2px 0 0; color: var(--muted); font-size: 14px; }}
  .card ul {{ list-style:none; padding:0; margin: 10px 0 0; }}
  .card li {{ padding: 7px 0; border-top: 1px solid #f1f3f7; }}
  .card li a {{ color: var(--ink); text-decoration:none; }}
  .card li a:hover {{ color: var(--accent); text-decoration: underline; }}
  .sol {{ font-size: 13px; color: var(--accent) !important; margin-left: 6px; }}
  .note {{ background:#fff; border-left: 4px solid var(--accent); padding: 16px 20px; border-radius: 10px;
           margin-top: 26px; color: #374151; font-size: 15px; }}
  footer {{ color: var(--muted); font-size: 14px; padding: 36px 0 48px; text-align:center; }}
</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    <h1>Машинное обучение с нуля</h1>
    <p class="lead">Курс для тех, кто никогда не программировал и боится формул. Ты будешь
      учиться по шагам: сначала запускаешь первую модель, а потом понимаешь, как она работает.</p>
    <div class="btns">
      <a class="btn btn-main" href="{link('Модуль_1', 'Урок_1.1_Первая_модель.ipynb')}">Начать с первого урока</a>
      <a class="btn btn-ghost" href="#modules">Все уроки</a>
    </div>
    <div class="facts">
      <span>Без установки программ</span>
      <span>Код запускается в браузере</span>
      <span>Около 6 месяцев по 6–8 ч в неделю</span>
    </div>
  </div>
</header>

<main class="wrap">
  <section class="block">
    <h2>Как здесь заниматься</h2>
    <p class="sub">Три простых шага, без настроек.</p>
    <div class="steps">
      <div class="step"><span class="n">1</span><h4>Открываешь урок</h4>
        <p>Нажимаешь на название урока. Первый запуск занимает около минуты: браузер загружает Python.</p></div>
      <div class="step"><span class="n">2</span><h4>Читаешь и запускаешь</h4>
        <p>Выбирай ячейку с кодом и нажимай <b>Shift + Enter</b>. Результат появится под ней.</p></div>
      <div class="step"><span class="n">3</span><h4>Пробуешь сам</h4>
        <p>В конце урока есть задания. Решения лежат рядом, но открывай их после попытки.</p></div>
    </div>
    <div class="playground">
      <div>
        <h3>Песочница: пиши свой код</h3>
        <p>Здесь нет обязательных заданий. Загружена таблица с чеками, экспериментируй сколько хочешь.</p>
      </div>
      <a class="btn btn-warm" href="lab/index.html?path={urllib.parse.quote('Песочница.ipynb')}">Открыть песочницу</a>
    </div>
  </section>

  <section class="block" id="modules">
    <h2>Программа</h2>
    <p class="sub">Модуль за модулем. Каждый заканчивается мини-проектом на настоящих данных.</p>
    <div class="grid">{''.join(cards)}
    </div>
    <div class="note">
      <b>Важно.</b> Код выполняется в твоём браузере, поэтому данные не уходят на чужие серверы.
      Чтобы сайт работал, нужен интернет. Если уроки открываются долго, подожди минуту и обнови страницу.
      Изменения в ноутбуках сохраняются только в этом браузере.
    </div>
  </section>
</main>

<footer>Курс «Машинное обучение с нуля» · 26 недель · 157 часов</footer>
</body>
</html>
'''
    # JupyterLite читает конфигурацию из корневого index.html: без этого блока лаборатория не открывается.
    config_block = '<script id="jupyter-config-data" type="application/json" data-jupyter-lite-root=".">{}</script>'
    page = page.replace('</body>', config_block + '\n</body>')
    with open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(page)
    print('ok: главная страница', os.path.join(DOCS, 'index.html'))


def main():
    run([PY, 'web/tools/build_web_contents.py'], ROOT)
    run([PY, 'web/tools/build_playground.py'], ROOT)
    if os.path.exists(DOCS):
        shutil.rmtree(DOCS)
    run([JUPYTER, 'lite', 'build', '--contents', 'contents', '--output-dir', DOCS], WEB)
    build_landing()


if __name__ == '__main__':
    main()

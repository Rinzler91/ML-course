# Веб-версия курса (JupyterLite)

Папка `docs/` в корне репозитория — готовый сайт курса. Ноутбуки открываются и запускаются прямо в браузере: ничего устанавливать не нужно, Google Colab не нужен.

## Как открыть

- **Опубликованный сайт (GitHub Pages):** Settings → Pages → Source: *Deploy from a branch*, Branch: `main`, folder: `/docs`. Адрес будет вида `https://<имя>.github.io/ML-course/`.
- **Локально:** открой `docs/index.html` через любой простой веб-сервер, например `python3 -m http.server 8000` в папке `docs/`, и зайди на `http://localhost:8000/lab/index.html`.

## Как работать

1. В меню выбери папку модуля (`Модуль_1` … `Модуль_8`) и открой урок.
2. При первом открытии выбери ядро **Python (Pyodide)**.
3. Первый запуск ячейки с `import pandas` или `sklearn` занимает 20–60 секунд: в браузер подгружаются библиотеки. Потом всё работает быстрее.
4. Запускай ячейки по одной (Shift+Enter) или через меню Run → Run All Cells.

## Важно

- **Нужен интернет** при первом открытии: ядро Pyodide загружается с CDN (`cdn.jsdelivr.net`).
- **Данные лежат в папке `data/`** сайта. Сеть для загрузки наборов не нужна, в отличие от Colab-версии.
- **Версия та же по смыслу, но код загрузки данных отличается:** `sns.load_dataset(...)` заменён на чтение CSV, ссылка на UCI заменена на локальный файл, `fetch_california_housing` заменён на локальный CSV. Цифры и выводы совпадают с Colab-версией.
- **Сохранения:** изменения в браузере сохраняются только в памяти браузера. Скачай ноутбук (File → Download), если хочешь сохранить свои правки.
- **Браузер:** работает в современных Chrome, Edge, Firefox и Safari.

## Как пересобрать

Нужно (на машине автора курса):

```bash
# 1. Ноутбуки для Colab уже лежат в Модуль_N/. Веб-версия строится из них.
python3 web/tools/build_web_contents.py      # создаёт web/contents/ (подмена загрузки данных)
pip install jupyterlite-core==0.5.1 jupyterlite-pyodide-kernel jupyter_server jupyterlab_server
cd web && jupyter lite build --contents contents --output-dir ../docs
```

- `web/tools/build_web_contents.py` — заменяет загрузку данных в копиях ноутбуков. Версия для Colab не меняется.
- `web/data/` — CSV-копии наборов (titanic, tips, penguins, California Housing, Adult) и `dtypes.json` (типы категорий, чтобы таблицы совпадали с seaborn).

Перед публикацией проверь, что ноутбуки открываются и запускаются. Проверка на момент сборки: все 80 ноутбуков выполнены локально с этими данными без ошибок, и вывод совпадает с Colab-версией (за исключением ссылки на UCI). В браузере (Pyodide) проверены девять ноутбуков из разных модулей.

## Пересборка сайта одной командой

Из папки курса (нужен venv с jupyterlite-core 0.5.1, jupyterlite-pyodide-kernel 0.5.2, jupyter_server, jupyterlab_server, libarchive-c):

    /tmp/jlvenv/bin/python3 web/tools/build_site.py

Скрипт готовит ноутбуки, создаёт «Песочницу», собирает JupyterLite в папку `docs/` и пишет главную страницу `docs/index.html`. Не удаляй блок `jupyter-config-data` из главной страницы: без него лаборатория не открывается.

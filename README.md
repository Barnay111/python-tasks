# Problem Set 5 — регулярные выражения

Автор: Barnay111

Обработка почтового архива `mailbox.txt` с помощью модуля `re`.
Каждый скрипт печатает результат в консоль и сохраняет найденные значения
в `output.txt` (как в условии).

| Скрипт | Задача |
|---|---|
| `task1.py` | имена аккаунтов отправителей из `From:` (`wagnermr@iupui.edu` → `wagnermr`) |
| `task3.py` | количество писем |
| `task4.py` | домены отправителей из `From:` (`wagnermr@iupui.edu` → `iupui.edu`) |
| `task5.py` | значения `X-DSPAM-Confidence` |
| `task9.py` | IP-адреса из `Received:` (только корректные октеты 0–255) |

## Архитектура (SOLID)

Общая логика — в `mailbox_core.py`, задача сводится к одному регулярному
выражению, переданному в `RegexExtractor`:

- **S** — чтение (`TextFileSource`), поиск (`RegexExtractor`) и вывод
  (`ConsoleSink`, `TextFileSink`) разделены.
- **O** — новая задача = новый шаблон или новый класс-извлекатель, ядро не трогаем.
- **L** — все извлекатели и приёмники взаимозаменяемы.
- **I** — интерфейсы из одного метода: `lines()` и `write()`.
- **D** — `TaskRunner` получает источник и приёмники извне, поэтому тесты
  работают на данных в памяти.

## Запуск

```bash
python task1.py
python task3.py
python task4.py
python task5.py
python task9.py
pytest
```

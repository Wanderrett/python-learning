# python-learning

Учебные проекты на Python: проверка сайтов, хеширование, генератор паролей, шифр Цезаря и определение спама.

## Скрипты

| Файл | Что делает | Запуск |
|---|---|---|
| `checker.py` | Проверяет, работает ли сайт (HTTP status-code) | `py checker.py` |
| `scanner.py` | Проверяет сразу список сайтов | `py scanner.py` |
| `hasher.py` | SHA-256 отпечаток текста или пароля | `py hasher.py` |
| `hasherPRO.py` | «Регистрация + вход» по хешу пароля | `py hasherPRO.py` |
| `passwords.py` | Генератор паролей заданной длины | `py passwords.py` |
| `cipher.py` | Шифр Цезаря: латиница и кириллица, заворот алфавита | `py cipher.py` |
| `spam_ai.py` | Определяет спам в сообщении (наивный байесовский классификатор) | `py spam_ai.py` |

## Зависимости

- Python 3.x
- `requests` для checker/scanner: `pip install requests`
- `scikit-learn` для spam_ai: `pip install scikit-learn`
# hr-ext
hr-ext

Учебный проект по ТЗ hr_ext (учет сотрудников, подразделений, должностей и кадровых операций).

Инструментарий и окружение
- Ноутбук: MacBook (macOS)
- IDE: IntelliJ IDEA 2025.2.4 (Community Edition)
- Стек: Python 3, FastAPI, PostgreSQL
- Схема базы данных: подготовлена в Draw.io (docs/db_schema.drawio и docs/db_schema.png)

Установка и запуск PostgreSQL на macOS
PostgreSQL устанавливала через Homebrew:
brew install postgresql@16 
brew services start postgresql@16
Создание базы данных через psql postgres:
   CREATE DATABASE hr_ext;

Работа с Git (консоль и IntelliJ IDEA)
   Основные команды в терминале:
- git status — посмотреть статус измененных и новых файлов
- git add . — добавить изменения в индекс
- git commit -m "сообщение" — создать локальный коммит
- git push — отправить коммиты на удаленный репозиторий
- git pull — забрать изменения с сервера
- git checkout -b <branch> — создать и переключиться на ветку
- git log --oneline — посмотреть краткую историю коммитов

В IntelliJ IDEA 2025.2.4 (Community Edition) для повседневной работы использую встроенную вкладку Git и окно Commit (Cmd + K для коммита, Cmd + Shift + K для пуша), а также удобно смотреть diff прямо перед отправкой.
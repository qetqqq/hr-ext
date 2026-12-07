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
1. brew install postgresql@16
2. brew services start postgresql@16
3. Создание базы данных через psql postgres:
   CREATE DATABASE hr_ext;
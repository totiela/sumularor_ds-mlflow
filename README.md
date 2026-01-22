# Быстрый старт

## Шаг 1: Установка зависимостей

```bash
# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt
```

## Шаг 2: Запуск Jupyter Notebook

```bash
jupyter notebook
```

Или используйте JupyterLab:

```bash
jupyter lab
```

Откройте файл `notebooks/mlflow_tutorial.ipynb` и выполните ячейки по порядку.

## Шаг 3: Запуск MLflow UI

**Важно:** Убедитесь, что вы запускаете команду из корневой директории проекта!

В отдельном терминале запустите:

```bash
# Windows:
start_mlflow_ui.bat

# Linux/Mac:
bash start_mlflow_ui.sh

# Или напрямую из корня проекта:
mlflow ui --backend-store-uri file:///путь/к/проекту/mlruns
```

Затем откройте браузер по адресу: **http://localhost:5000**

### Если эксперименты не отображаются:

1. Проверьте, что папка `mlruns` существует в корне проекта
2. Убедитесь, что вы запускаете `mlflow ui` из корневой директории проекта
3. Проверьте, что в notebook установлен правильный tracking URI (ячейка 4)
4. Перезапустите ячейку 4 в notebook после изменения tracking URI

## Что дальше?

1. Выполните все ячейки в `notebooks/mlflow_tutorial.ipynb`
2. Изучите результаты экспериментов в MLflow UI
3. Попробуйте изменить параметры моделей и запустить новые эксперименты
4. Изучите код в `src/utils.py` для дополнительных функций

## Полезные команды

```bash
# Просмотр всех экспериментов через CLI
mlflow experiments list

# Просмотр запусков конкретного эксперимента
mlflow runs list --experiment-id <experiment_id>

# Загрузка модели
mlflow models serve -m runs:/<run_id>/model
```

"""
Вспомогательные функции для работы с MLflow
"""
import mlflow
import pandas as pd
from typing import Dict, Any


def log_experiment_info(experiment_name: str) -> None:
    """
    Выводит информацию о текущем эксперименте
    
    Args:
        experiment_name: Название эксперимента
    """
    try:
        experiment = mlflow.get_experiment_by_name(experiment_name)
        if experiment:
            print(f"Эксперимент: {experiment.name}")
            print(f"ID: {experiment.experiment_id}")
            print(f"Артефакты: {experiment.artifact_location}")
        else:
            print(f"Эксперимент '{experiment_name}' не найден")
    except Exception as e:
        print(f"Ошибка при получении информации об эксперименте: {e}")


def compare_runs(experiment_name: str, metric: str = "test_r2") -> pd.DataFrame:
    """
    Сравнивает все запуски эксперимента по указанной метрике
    
    Args:
        experiment_name: Название эксперимента
        metric: Название метрики для сравнения
        
    Returns:
        DataFrame с результатами сравнения
    """
    try:
        experiment = mlflow.get_experiment_by_name(experiment_name)
        if not experiment:
            print(f"Эксперимент '{experiment_name}' не найден")
            return pd.DataFrame()
        
        runs = mlflow.search_runs(experiment_ids=[experiment.experiment_id])
        
        if len(runs) == 0:
            print("Запуски не найдены")
            return pd.DataFrame()
        
        metric_col = f"metrics.{metric}"
        if metric_col not in runs.columns:
            print(f"Метрика '{metric}' не найдена")
            return pd.DataFrame()
        
        # Сортируем по метрике
        runs_sorted = runs.sort_values(by=metric_col, ascending=False)
        
        return runs_sorted
        
    except Exception as e:
        print(f"Ошибка при сравнении запусков: {e}")
        return pd.DataFrame()


def get_best_model_uri(experiment_name: str, metric: str = "test_r2", maximize: bool = True) -> str:
    """
    Получает URI лучшей модели по указанной метрике
    
    Args:
        experiment_name: Название эксперимента
        metric: Название метрики
        maximize: Если True, ищет максимальное значение, иначе минимальное
        
    Returns:
        URI модели в формате runs:/<run_id>/model
    """
    runs = compare_runs(experiment_name, metric)
    
    if runs.empty:
        raise ValueError("Не найдено запусков для сравнения")
    
    metric_col = f"metrics.{metric}"
    
    if maximize:
        best_run = runs.iloc[0]  # Первая строка после сортировки по убыванию
    else:
        best_run = runs.iloc[-1]  # Последняя строка после сортировки по убыванию
    
    run_id = best_run['run_id']
    model_uri = f"runs:/{run_id}/model"
    
    return model_uri

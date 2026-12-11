"""
Machine learning model utilities for the Hit Song Challenge.

This module provides functions for training, predicting, and evaluating
simple classification models based on song features.
"""

import numpy as np
import pandas as pd
from typing import Tuple, Dict


def make_predictions(
    df: pd.DataFrame,
    tempo_threshold: int,
    energy_threshold: int
) -> np.ndarray:
    """
    Generate predictions using a rule-based model.
    
    A song is predicted to be a hit if its tempo >= tempo_threshold
    AND its energy >= energy_threshold.
    
    Args:
        df: DataFrame with 'Tempo' and 'Energy' columns
        tempo_threshold: Minimum tempo for hit prediction
        energy_threshold: Minimum energy for hit prediction
    
    Returns:
        Array of predictions (0 or 1)
    """
    predictions = (
        (df['Tempo'] >= tempo_threshold) &
        (df['Energy'] >= energy_threshold)
    ).astype(int)
    return predictions.values


def calculate_accuracy(predictions: np.ndarray, actual: np.ndarray) -> float:
    """
    Calculate accuracy as the percentage of correct predictions.
    
    Args:
        predictions: Array of predicted values
        actual: Array of actual values
    
    Returns:
        Accuracy as a percentage (0-100)
    """
    if len(predictions) == 0:
        return 0.0
    correct = np.sum(predictions == actual)
    return (correct / len(predictions)) * 100


def calculate_confusion_matrix(
    predictions: np.ndarray,
    actual: np.ndarray
) -> Dict[str, int]:
    """
    Calculate confusion matrix for binary classification.
    
    Args:
        predictions: Array of predicted values
        actual: Array of actual values
    
    Returns:
        Dictionary with keys: 'TP', 'FP', 'FN', 'TN'
        TP: True Positives (correctly predicted hits)
        FP: False Positives (false alarms)
        FN: False Negatives (missed hits)
        TN: True Negatives (correctly predicted non-hits)
    """
    tp = np.sum((predictions == 1) & (actual == 1))
    fp = np.sum((predictions == 1) & (actual == 0))
    fn = np.sum((predictions == 0) & (actual == 1))
    tn = np.sum((predictions == 0) & (actual == 0))
    
    return {
        'TP': int(tp),
        'FP': int(fp),
        'FN': int(fn),
        'TN': int(tn)
    }


def calculate_score(
    exploration_complete: bool,
    training_accuracy: float,
    testing_accuracy: float,
    reflection_complete: bool
) -> int:
    """
    Calculate the student's total score (0-100 points).
    
    Scoring breakdown:
    - Data exploration questions: 15 points (all or nothing)
    - Training accuracy: 25 points (proportional)
    - Testing accuracy: 50 points (proportional)
    - Reflection activity: 10 points (all or nothing)
    
    Args:
        exploration_complete: Whether exploration questions were answered
        training_accuracy: Training accuracy (0-100)
        testing_accuracy: Testing accuracy (0-100)
        reflection_complete: Whether reflection was completed
    
    Returns:
        Total score (0-100)
    """
    score = 0
    
    # Exploration points
    if exploration_complete:
        score += 15
    
    # Training points (proportional)
    score += int((training_accuracy / 100) * 25)
    
    # Testing points (proportional)
    score += int((testing_accuracy / 100) * 50)
    
    # Reflection points
    if reflection_complete:
        score += 10
    
    # Ensure score doesn't exceed 100
    return min(score, 100)


def determine_achievements(
    exploration_complete: bool,
    training_accuracy: float,
    testing_accuracy: float,
    ai_comparison_complete: bool
) -> Dict[str, bool]:
    """
    Determine which achievement badges the student has earned.
    
    Args:
        exploration_complete: Whether exploration questions were answered
        training_accuracy: Training accuracy (0-100)
        testing_accuracy: Testing accuracy (0-100)
        ai_comparison_complete: Whether AI comparison was completed
    
    Returns:
        Dictionary of achievement statuses
    """
    achievements = {
        'data_explorer': exploration_complete,
        'pattern_detective': training_accuracy >= 80,
        'model_master': training_accuracy >= 100,
        'prediction_pro': testing_accuracy >= 80,
        'ai_challenger': ai_comparison_complete,
        'data_scientist': (
            exploration_complete and
            training_accuracy >= 100 and
            testing_accuracy >= 50
        )
    }
    return achievements

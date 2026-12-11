"""
Hit Song Challenge Utilities Package

This package contains utility modules for machine learning models,
data visualization, and application helpers.
"""

from .model import (
    make_predictions,
    calculate_accuracy,
    calculate_confusion_matrix,
    calculate_score,
    determine_achievements
)

from .visualizations import (
    COLORS,
    create_data_exploration_scatter,
    create_training_scatter,
    create_accuracy_comparison_chart,
    create_confusion_matrix_chart,
    create_ai_comparison_chart
)

__all__ = [
    'make_predictions',
    'calculate_accuracy',
    'calculate_confusion_matrix',
    'calculate_score',
    'determine_achievements',
    'COLORS',
    'create_data_exploration_scatter',
    'create_training_scatter',
    'create_accuracy_comparison_chart',
    'create_confusion_matrix_chart',
    'create_ai_comparison_chart'
]

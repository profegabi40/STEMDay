"""
Unit tests for the Hit Song Challenge application.

Tests core functionality including predictions, accuracy calculations,
confusion matrices, and scoring logic.
"""

import unittest
import numpy as np
import pandas as pd
from utils.model import (
    make_predictions,
    calculate_accuracy,
    calculate_confusion_matrix,
    calculate_score,
    determine_achievements
)


class TestPredictions(unittest.TestCase):
    """Test prediction functionality."""
    
    def setUp(self):
        """Create a simple test dataset."""
        self.df = pd.DataFrame({
            'Song': ['A', 'B', 'C', 'D'],
            'Tempo': [120, 80, 140, 100],
            'Energy': [80, 40, 90, 50],
            'Hit': [1, 0, 1, 0]
        })
    
    def test_predictions_basic(self):
        """Test that predictions are generated correctly."""
        predictions = make_predictions(self.df, tempo_threshold=110, energy_threshold=70)
        expected = np.array([1, 0, 1, 0])
        np.testing.assert_array_equal(predictions, expected)
    
    def test_predictions_all_hits(self):
        """Test predictions with very low thresholds (all should be hits)."""
        predictions = make_predictions(self.df, tempo_threshold=50, energy_threshold=20)
        expected = np.array([1, 1, 1, 1])
        np.testing.assert_array_equal(predictions, expected)
    
    def test_predictions_no_hits(self):
        """Test predictions with very high thresholds (no hits)."""
        predictions = make_predictions(self.df, tempo_threshold=200, energy_threshold=100)
        expected = np.array([0, 0, 0, 0])
        np.testing.assert_array_equal(predictions, expected)
    
    def test_predictions_tempo_only(self):
        """Test predictions based on tempo only."""
        predictions = make_predictions(self.df, tempo_threshold=130, energy_threshold=0)
        expected = np.array([0, 0, 1, 0])
        np.testing.assert_array_equal(predictions, expected)
    
    def test_predictions_energy_only(self):
        """Test predictions based on energy only."""
        predictions = make_predictions(self.df, tempo_threshold=0, energy_threshold=80)
        expected = np.array([1, 0, 1, 0])
        np.testing.assert_array_equal(predictions, expected)


class TestAccuracy(unittest.TestCase):
    """Test accuracy calculation."""
    
    def test_perfect_accuracy(self):
        """Test perfect predictions."""
        predictions = np.array([1, 0, 1, 0])
        actual = np.array([1, 0, 1, 0])
        accuracy = calculate_accuracy(predictions, actual)
        self.assertEqual(accuracy, 100.0)
    
    def test_zero_accuracy(self):
        """Test completely wrong predictions."""
        predictions = np.array([1, 0, 1, 0])
        actual = np.array([0, 1, 0, 1])
        accuracy = calculate_accuracy(predictions, actual)
        self.assertEqual(accuracy, 0.0)
    
    def test_partial_accuracy(self):
        """Test partially correct predictions."""
        predictions = np.array([1, 0, 1, 0, 1])
        actual = np.array([1, 1, 1, 0, 1])
        accuracy = calculate_accuracy(predictions, actual)
        expected = 80.0  # 4 out of 5 correct
        self.assertEqual(accuracy, expected)
    
    def test_empty_arrays(self):
        """Test with empty arrays."""
        predictions = np.array([])
        actual = np.array([])
        accuracy = calculate_accuracy(predictions, actual)
        self.assertEqual(accuracy, 0.0)


class TestConfusionMatrix(unittest.TestCase):
    """Test confusion matrix calculation."""
    
    def test_perfect_predictions(self):
        """Test confusion matrix with perfect predictions."""
        predictions = np.array([1, 0, 1, 0, 1, 0])
        actual = np.array([1, 0, 1, 0, 1, 0])
        cm = calculate_confusion_matrix(predictions, actual)
        self.assertEqual(cm['TP'], 3)
        self.assertEqual(cm['FP'], 0)
        self.assertEqual(cm['FN'], 0)
        self.assertEqual(cm['TN'], 3)
    
    def test_all_false_positives(self):
        """Test confusion matrix with all false positives."""
        predictions = np.array([1, 1, 1])
        actual = np.array([0, 0, 0])
        cm = calculate_confusion_matrix(predictions, actual)
        self.assertEqual(cm['TP'], 0)
        self.assertEqual(cm['FP'], 3)
        self.assertEqual(cm['FN'], 0)
        self.assertEqual(cm['TN'], 0)
    
    def test_all_false_negatives(self):
        """Test confusion matrix with all false negatives."""
        predictions = np.array([0, 0, 0])
        actual = np.array([1, 1, 1])
        cm = calculate_confusion_matrix(predictions, actual)
        self.assertEqual(cm['TP'], 0)
        self.assertEqual(cm['FP'], 0)
        self.assertEqual(cm['FN'], 3)
        self.assertEqual(cm['TN'], 0)
    
    def test_mixed_predictions(self):
        """Test confusion matrix with mixed predictions."""
        predictions = np.array([1, 1, 0, 0, 1, 0])
        actual = np.array([1, 0, 0, 1, 1, 0])
        cm = calculate_confusion_matrix(predictions, actual)
        self.assertEqual(cm['TP'], 2)  # Indices 0, 4
        self.assertEqual(cm['FP'], 1)  # Index 1
        self.assertEqual(cm['FN'], 1)  # Index 3
        self.assertEqual(cm['TN'], 2)  # Indices 2, 5


class TestScoring(unittest.TestCase):
    """Test scoring logic."""
    
    def test_perfect_score(self):
        """Test perfect score (100 points)."""
        score = calculate_score(
            exploration_complete=True,
            training_accuracy=100,
            testing_accuracy=100,
            reflection_complete=True
        )
        self.assertEqual(score, 100)
    
    def test_zero_score(self):
        """Test zero score."""
        score = calculate_score(
            exploration_complete=False,
            training_accuracy=0,
            testing_accuracy=0,
            reflection_complete=False
        )
        self.assertEqual(score, 0)
    
    def test_exploration_only(self):
        """Test score with only exploration complete."""
        score = calculate_score(
            exploration_complete=True,
            training_accuracy=0,
            testing_accuracy=0,
            reflection_complete=False
        )
        self.assertEqual(score, 15)
    
    def test_training_accuracy_points(self):
        """Test that training accuracy awards correct points."""
        score = calculate_score(
            exploration_complete=False,
            training_accuracy=50,
            testing_accuracy=0,
            reflection_complete=False
        )
        # 50% of 25 points = 12-13 points
        self.assertGreaterEqual(score, 12)
        self.assertLessEqual(score, 13)
    
    def test_testing_accuracy_points(self):
        """Test that testing accuracy awards correct points."""
        score = calculate_score(
            exploration_complete=False,
            training_accuracy=0,
            testing_accuracy=100,
            reflection_complete=False
        )
        # 100% of 50 points = 50 points
        self.assertEqual(score, 50)
    
    def test_reflection_only(self):
        """Test score with only reflection complete."""
        score = calculate_score(
            exploration_complete=False,
            training_accuracy=0,
            testing_accuracy=0,
            reflection_complete=True
        )
        self.assertEqual(score, 10)
    
    def test_score_capped_at_100(self):
        """Test that score never exceeds 100."""
        score = calculate_score(
            exploration_complete=True,
            training_accuracy=100,
            testing_accuracy=100,
            reflection_complete=True
        )
        self.assertLessEqual(score, 100)


class TestAchievements(unittest.TestCase):
    """Test achievement badge logic."""
    
    def test_data_explorer(self):
        """Test Data Explorer achievement."""
        achievements = determine_achievements(
            exploration_complete=True,
            training_accuracy=0,
            testing_accuracy=0,
            ai_comparison_complete=False
        )
        self.assertTrue(achievements['data_explorer'])
    
    def test_pattern_detective(self):
        """Test Pattern Detective achievement (80% training)."""
        achievements = determine_achievements(
            exploration_complete=False,
            training_accuracy=80,
            testing_accuracy=0,
            ai_comparison_complete=False
        )
        self.assertTrue(achievements['pattern_detective'])
    
    def test_model_master(self):
        """Test Model Master achievement (100% training)."""
        achievements = determine_achievements(
            exploration_complete=False,
            training_accuracy=100,
            testing_accuracy=0,
            ai_comparison_complete=False
        )
        self.assertTrue(achievements['model_master'])
    
    def test_prediction_pro(self):
        """Test Prediction Pro achievement (80% testing)."""
        achievements = determine_achievements(
            exploration_complete=False,
            training_accuracy=0,
            testing_accuracy=80,
            ai_comparison_complete=False
        )
        self.assertTrue(achievements['prediction_pro'])
    
    def test_ai_challenger(self):
        """Test AI Challenger achievement."""
        achievements = determine_achievements(
            exploration_complete=False,
            training_accuracy=0,
            testing_accuracy=0,
            ai_comparison_complete=True
        )
        self.assertTrue(achievements['ai_challenger'])
    
    def test_data_scientist(self):
        """Test Data Scientist achievement (all requirements)."""
        achievements = determine_achievements(
            exploration_complete=True,
            training_accuracy=100,
            testing_accuracy=50,
            ai_comparison_complete=False
        )
        self.assertTrue(achievements['data_scientist'])
    
    def test_data_scientist_incomplete(self):
        """Test that Data Scientist requires all criteria."""
        # Missing exploration
        achievements = determine_achievements(
            exploration_complete=False,
            training_accuracy=100,
            testing_accuracy=50,
            ai_comparison_complete=False
        )
        self.assertFalse(achievements['data_scientist'])
        
        # Missing training accuracy
        achievements = determine_achievements(
            exploration_complete=True,
            training_accuracy=99,
            testing_accuracy=50,
            ai_comparison_complete=False
        )
        self.assertFalse(achievements['data_scientist'])
        
        # Testing accuracy too low
        achievements = determine_achievements(
            exploration_complete=True,
            training_accuracy=100,
            testing_accuracy=49,
            ai_comparison_complete=False
        )
        self.assertFalse(achievements['data_scientist'])


if __name__ == '__main__':
    unittest.main()

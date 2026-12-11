"""
Configuration and constants for the Hit Song Challenge application.
"""

# Branding and color palette (Cuesta College)
COLORS = {
    'primary_green': '#008445',
    'black': '#000000',
    'white': '#FFFFFF',
    'light_gray': '#F4F6F5',
    'gold_accent': '#FFC857',
}

# Application configuration
APP_TITLE = "The Hit Song Challenge"
APP_SUBTITLE = "Think Like a Data Scientist!"

# URLs (empty string means button will not display)
URLS = {
    'cuesta_home': '',  # Replace with actual URL
    'data_science_program': '',  # Replace with actual URL
    'admissions': '',  # Replace with actual URL
}

# Instructor guide content
INSTRUCTOR_GUIDE = {
    'title': 'Instructor Guide',
    'schedule': [
        ('Introduction', '3 minutes'),
        ('Data exploration', '5 minutes'),
        ('Model training', '7 minutes'),
        ('Testing', '5 minutes'),
        ('Model evaluation', '4 minutes'),
        ('AI comparison', '3 minutes'),
        ('College and career connection', '3 minutes'),
    ],
    'learning_objectives': [
        'Students can explain what a feature and target variable are',
        'Students can describe how machine learning models learn from data',
        'Students can evaluate model performance using accuracy and confusion matrices',
        'Students understand the difference between training and testing data',
        'Students can apply machine learning concepts to real-world problems',
    ],
    'optimal_thresholds': {
        'tempo': 115,
        'energy': 68,
    },
    'discussion_questions': [
        'What patterns did you notice in the training data?',
        'Did your model perform differently on training vs. testing data? Why?',
        'What additional features could improve predictions?',
        'How is this similar to how Netflix or Spotify make recommendations?',
        'What ethical questions should data scientists consider?',
    ],
}

# Data science career paths
CAREER_EXAMPLES = [
    {
        'field': 'Music and Entertainment',
        'example': 'Spotify uses data science to predict which songs will trend and personalize recommendations for millions of listeners.',
        'emoji': '🎵'
    },
    {
        'field': 'Sports Analytics',
        'example': 'Teams use data to predict player performance, optimize strategies, and improve recruitment decisions.',
        'emoji': '⚽'
    },
    {
        'field': 'Healthcare',
        'example': 'Doctors use machine learning to diagnose diseases, predict patient outcomes, and discover new treatments.',
        'emoji': '🏥'
    },
    {
        'field': 'Environmental Science',
        'example': 'Scientists predict climate patterns, track pollution levels, and monitor ecosystem health using data analysis.',
        'emoji': '🌍'
    },
    {
        'field': 'Business and Finance',
        'example': 'Companies predict customer behavior, optimize prices, detect fraud, and forecast sales using data models.',
        'emoji': '📊'
    },
    {
        'field': 'Artificial Intelligence',
        'example': 'AI researchers train neural networks to recognize images, understand language, and play complex games.',
        'emoji': '🤖'
    },
    {
        'field': 'Video Games',
        'example': 'Game developers use AI and data analysis to create intelligent opponents and personalize player experiences.',
        'emoji': '🎮'
    },
    {
        'field': 'Social Media',
        'example': 'Platforms like TikTok and Instagram use machine learning to recommend content and detect harmful behavior.',
        'emoji': '📱'
    },
]

# Achievement badge definitions
ACHIEVEMENTS = {
    'data_explorer': {
        'name': 'Data Explorer',
        'description': 'Completed the data exploration questions',
        'emoji': '🔍',
        'requirement': 'exploration_complete'
    },
    'pattern_detective': {
        'name': 'Pattern Detective',
        'description': 'Achieved at least 80% training accuracy',
        'emoji': '🕵️',
        'requirement': 'training_accuracy >= 80'
    },
    'model_master': {
        'name': 'Model Master',
        'description': 'Achieved 100% training accuracy',
        'emoji': '🏆',
        'requirement': 'training_accuracy >= 100'
    },
    'prediction_pro': {
        'name': 'Prediction Pro',
        'description': 'Achieved at least 80% testing accuracy',
        'emoji': '🎯',
        'requirement': 'testing_accuracy >= 80'
    },
    'ai_challenger': {
        'name': 'AI Challenger',
        'description': 'Completed the AI comparison activity',
        'emoji': '🤖',
        'requirement': 'ai_comparison_complete'
    },
    'data_scientist': {
        'name': 'Data Scientist',
        'description': 'Completed the core activity with excellence',
        'emoji': '👨‍🔬',
        'requirement': 'all_requirements_met'
    },
}

# Data science workflow stages
DATA_SCIENCE_WORKFLOW = [
    {
        'step': 1,
        'title': 'Ask a Question',
        'description': 'What makes songs become hits?',
        'activity': 'You chose to investigate music popularity patterns.',
        'emoji': '❓'
    },
    {
        'step': 2,
        'title': 'Collect Data',
        'description': 'Gather measurements on many songs',
        'activity': 'You explored tempo and energy measurements from 12 training songs.',
        'emoji': '📊'
    },
    {
        'step': 3,
        'title': 'Explore and Visualize',
        'description': 'Look for patterns in the data',
        'activity': 'You created scatter plots to discover relationships between features.',
        'emoji': '📈'
    },
    {
        'step': 4,
        'title': 'Build a Model',
        'description': 'Create a decision rule or algorithm',
        'activity': 'You manually set thresholds to create your prediction rule.',
        'emoji': '🛠️'
    },
    {
        'step': 5,
        'title': 'Evaluate Predictions',
        'description': 'Test on new, unseen data',
        'activity': 'You evaluated your model on 6 new songs and calculated accuracy.',
        'emoji': '✅'
    },
    {
        'step': 6,
        'title': 'Communicate Results',
        'description': 'Share insights and findings',
        'activity': 'You compared your results with an AI model.',
        'emoji': '💬'
    },
]

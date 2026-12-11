"""
The Hit Song Challenge: Think Like a Data Scientist!

An interactive Streamlit web application for Cuesta College's High School STEM Day.
Introduces high school students to data science, machine learning, and predictive modeling.
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
import sys
from pathlib import Path

# Add utils to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.model import (
    make_predictions,
    calculate_accuracy,
    calculate_confusion_matrix,
    calculate_score,
    determine_achievements
)
from utils.visualizations import (
    COLORS,
    create_data_exploration_scatter,
    create_training_scatter,
    create_accuracy_comparison_chart,
    create_confusion_matrix_chart,
    create_ai_comparison_chart
)
from config import (
    APP_TITLE,
    APP_SUBTITLE,
    URLS,
    INSTRUCTOR_GUIDE,
    ACHIEVEMENTS,
    CAREER_EXAMPLES,
    DATA_SCIENCE_WORKFLOW
)


# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .metric-card {
        background-color: #F4F6F5;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #008445;
        margin: 10px 0;
    }
    .stage-header {
        font-size: 2.5em;
        font-weight: bold;
        color: #008445;
        margin: 20px 0;
    }
    .achievement-badge {
        display: inline-block;
        background-color: #008445;
        color: white;
        padding: 10px 20px;
        border-radius: 20px;
        margin: 5px;
        font-weight: bold;
    }
    .footer {
        text-align: center;
        margin-top: 40px;
        padding-top: 20px;
        border-top: 1px solid #ddd;
        font-size: 0.9em;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)


# Load datasets
@st.cache_data
def load_training_data():
    """Load training dataset from CSV."""
    return pd.read_csv('data/training_songs.csv')


@st.cache_data
def load_testing_data():
    """Load testing dataset from CSV."""
    return pd.read_csv('data/testing_songs.csv')


# Initialize session state
def initialize_session_state():
    """Initialize all session state variables."""
    if 'current_stage' not in st.session_state:
        st.session_state.current_stage = 0
    if 'team_nickname' not in st.session_state:
        st.session_state.team_nickname = ''
    if 'exploration_answers' not in st.session_state:
        st.session_state.exploration_answers = {}
    if 'tempo_threshold' not in st.session_state:
        st.session_state.tempo_threshold = 120
    if 'energy_threshold' not in st.session_state:
        st.session_state.energy_threshold = 75
    if 'locked_tempo_threshold' not in st.session_state:
        st.session_state.locked_tempo_threshold = None
    if 'locked_energy_threshold' not in st.session_state:
        st.session_state.locked_energy_threshold = None
    if 'model_locked' not in st.session_state:
        st.session_state.model_locked = False
    if 'training_accuracy' not in st.session_state:
        st.session_state.training_accuracy = 0.0
    if 'testing_accuracy' not in st.session_state:
        st.session_state.testing_accuracy = None
    if 'submitted_predictions' not in st.session_state:
        st.session_state.submitted_predictions = None
    if 'ai_model_trained' not in st.session_state:
        st.session_state.ai_model_trained = False
    if 'ai_train_accuracy' not in st.session_state:
        st.session_state.ai_train_accuracy = None
    if 'ai_test_accuracy' not in st.session_state:
        st.session_state.ai_test_accuracy = None
    if 'ai_predictions' not in st.session_state:
        st.session_state.ai_predictions = None
    if 'reflection_response' not in st.session_state:
        st.session_state.reflection_response = ''
    if 'final_score' not in st.session_state:
        st.session_state.final_score = None
    if 'show_celebration' not in st.session_state:
        st.session_state.show_celebration = False
    if 'instructor_mode' not in st.session_state:
        st.session_state.instructor_mode = False


# Stage functions
def stage_welcome():
    """Stage 1: Welcome"""
    st.markdown('<div class="stage-header">🎵 The Hit Song Challenge</div>', unsafe_allow_html=True)
    st.markdown(f'### {APP_SUBTITLE}')
    
    st.markdown("""
    > You have just been hired as a data scientist for a music streaming company. 
    > Your objective is to discover what makes songs popular, build a prediction model, 
    > and use it to identify the next big hit. Can your model outperform artificial intelligence?
    """)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("### Learning Objectives")
        st.markdown("✓ Discover patterns hidden in data")
        st.markdown("✓ Build and test a prediction model")
        st.markdown("✓ Explore how artificial intelligence learns from data")
    
    with col2:
        st.markdown("### About This Activity")
        st.markdown("⏱️ Time needed: 25-30 minutes")
        st.markdown("👥 Team-friendly challenge")
        st.markdown("🏆 Earn achievements and compete")
    
    st.markdown("---")
    st.markdown("### Your Team")
    team_nickname = st.text_input(
        "Enter your team nickname (optional):",
        value=st.session_state.team_nickname,
        key='nickname_input'
    )
    st.session_state.team_nickname = team_nickname
    
    st.markdown("---")
    if st.button("🚀 Start Your Challenge", key='welcome_start'):
        st.session_state.current_stage = 1
        st.rerun()




def stage_explore_data():
    """Stage 2: Explore the Data"""
    st.markdown('<div class="stage-header">📊 Explore the Data</div>', unsafe_allow_html=True)
    
    df_train = load_training_data()
    
    st.markdown("""
    Let's meet the data! We have information about past songs and whether they became hits.
    Each song has two features we can use to make predictions.
    """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"<div class='metric-card'><b>Total Songs</b><br>{len(df_train)}</div>", unsafe_allow_html=True)
    with col2:
        hits = (df_train['Hit'] == 1).sum()
        st.markdown(f"<div class='metric-card'><b>Hits</b><br>{hits}</div>", unsafe_allow_html=True)
    with col3:
        non_hits = (df_train['Hit'] == 0).sum()
        st.markdown(f"<div class='metric-card'><b>Non-Hits</b><br>{non_hits}</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        avg_tempo = df_train['Tempo'].mean()
        st.markdown(f"<div class='metric-card'><b>Average Tempo</b><br>{avg_tempo:.1f} BPM</div>", unsafe_allow_html=True)
    with col2:
        avg_energy = df_train['Energy'].mean()
        st.markdown(f"<div class='metric-card'><b>Average Energy</b><br>{avg_energy:.1f}</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### Understanding the Features")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        **🎼 Tempo (BPM)**
        
        How fast a song is, measured in beats per minute.
        - Lower = Slower, chiller vibes
        - Higher = Faster, energetic beat
        """)
    
    with col2:
        st.markdown("""
        **⚡ Energy**
        
        How energetic a song feels, from 0 to 100.
        - Lower = Calm, mellow
        - Higher = Intense, powerful
        """)
    
    with col3:
        st.markdown("""
        **🏆 Hit**
        
        Did this song reach a popularity threshold?
        - ✓ Yes = Became a hit!
        - ✗ No = Did not reach threshold
        """)
    
    st.markdown("---")
    st.markdown("### Interactive Chart")
    fig = create_data_exploration_scatter(df_train)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Explore the Data Table")
    if st.checkbox("📋 Show all songs"):
        st.dataframe(df_train, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Reflect on the Data")
    
    q1 = st.radio(
        "❓ Do hit songs generally have higher energy?",
        ["", "Yes, hit songs tend to have more energy", "No, energy doesn't seem to matter", "It depends on other factors"],
        key='q1'
    )
    
    q2 = st.radio(
        "❓ Do faster songs always become hits?",
        ["", "Yes, faster songs are always hits", "No, tempo alone doesn't guarantee hits", "Only very fast songs are hits"],
        key='q2'
    )
    
    q3 = st.radio(
        "❓ Which variable appears most useful for predicting popularity?",
        ["", "Tempo (speed)", "Energy (intensity)", "Both seem equally useful", "Neither seems useful"],
        key='q3'
    )
    
    if q1 and q2 and q3:
        st.session_state.exploration_answers = {'q1': q1, 'q2': q2, 'q3': q3}
        st.success("✓ Great observations! You're thinking like a data scientist!")
        
        if st.button("Continue to Model Training", key='explore_continue'):
            st.session_state.current_stage = 2
            st.rerun()
    else:
        st.info("👉 Please answer all questions to continue.")


def stage_train_model():
    """Stage 3: Train Your Model"""
    st.markdown('<div class="stage-header">🤖 Train Your Model</div>', unsafe_allow_html=True)
    
    df_train = load_training_data()
    
    st.markdown("""
    Now you'll build your own machine learning model by setting two thresholds.
    
    **Your Model Rule:**
    A song is predicted to be a hit if **BOTH** conditions are true:
    1. Tempo >= Your tempo threshold
    2. Energy >= Your energy threshold
    
    Adjust the sliders to get the best training accuracy!
    """)
    
    if st.session_state.model_locked:
        st.warning("🔒 Your model is locked. Click 'Reset Model' to try again.")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Locked Tempo", st.session_state.locked_tempo_threshold)
        with col2:
            st.metric("Locked Energy", st.session_state.locked_energy_threshold)
    else:
        col1, col2 = st.columns(2)
        with col1:
            tempo = st.slider(
                "⏱️ Minimum Tempo (BPM)",
                min_value=60,
                max_value=160,
                step=5,
                value=st.session_state.tempo_threshold,
                key='tempo_slider'
            )
            st.session_state.tempo_threshold = tempo
        
        with col2:
            energy = st.slider(
                "⚡ Minimum Energy",
                min_value=0,
                max_value=100,
                step=5,
                value=st.session_state.energy_threshold,
                key='energy_slider'
            )
            st.session_state.energy_threshold = energy
    
    # Calculate predictions and accuracy
    predictions = make_predictions(df_train, st.session_state.tempo_threshold, st.session_state.energy_threshold)
    actual = df_train['Hit'].values
    accuracy = calculate_accuracy(predictions, actual)
    st.session_state.training_accuracy = accuracy
    
    cm = calculate_confusion_matrix(predictions, actual)
    
    st.markdown("---")
    st.markdown("### Your Decision Boundaries")
    
    if not st.session_state.model_locked:
        st.markdown(f"""
        **Your current rule:**
        > If (Tempo ≥ **{st.session_state.tempo_threshold} BPM**) AND (Energy ≥ **{st.session_state.energy_threshold}**), predict HIT ✓
        """)
    
    fig = create_training_scatter(df_train, st.session_state.tempo_threshold, st.session_state.energy_threshold)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Performance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Training Accuracy", f"{accuracy:.1f}%")
    with col2:
        st.metric("Correct", cm['TP'] + cm['TN'])
    with col3:
        st.metric("Incorrect", cm['FP'] + cm['FN'])
    with col4:
        if accuracy == 100:
            st.metric("Status", "🎉 Perfect!")
            if not st.session_state.show_celebration:
                st.balloons()
                st.session_state.show_celebration = True

    
    st.markdown("---")
    st.markdown("### Confusion Matrix")
    
    col1, col2 = st.columns(2)
    with col1:
        fig_cm = create_confusion_matrix_chart(cm, 'Training Confusion Matrix')
        st.plotly_chart(fig_cm, use_container_width=True)
    
    with col2:
        st.markdown("""
        **Understanding the Results:**
        
        - **True Positives (TP):** Correctly predicted hits ✓
        - **False Positives (FP):** False alarms - predicted hit but wasn't
        - **False Negatives (FN):** Missed hits - didn't predict hit but should have
        - **True Negatives (TN):** Correctly predicted non-hits ✓
        """)
        st.markdown(f"""
        **Your Results:**
        - Correctly predicted hits: **{cm['TP']}**
        - False alarms: **{cm['FP']}**
        - Missed hits: **{cm['FN']}**
        - Correctly predicted non-hits: **{cm['TN']}**
        """)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.session_state.model_locked:
            if st.button("🔄 Reset Model", key='reset_model'):
                st.session_state.tempo_threshold = 120
                st.session_state.energy_threshold = 75
                st.session_state.model_locked = False
                st.session_state.locked_tempo_threshold = None
                st.session_state.locked_energy_threshold = None
                st.session_state.show_celebration = False
                st.rerun()
    
    with col2:
        if not st.session_state.model_locked:
            if st.button("🔒 Lock In My Model", key='lock_model'):
                st.session_state.locked_tempo_threshold = st.session_state.tempo_threshold
                st.session_state.locked_energy_threshold = st.session_state.energy_threshold
                st.session_state.model_locked = True
                st.success("✓ Model locked! Ready to test on new songs.")
                st.rerun()
    
    with col3:
        if st.session_state.model_locked:
            if st.button("📊 Predict New Songs", key='go_to_predict'):
                st.session_state.current_stage = 3
                st.rerun()


def stage_predict_songs():
    """Stage 4: Predict New Songs"""
    st.markdown('<div class="stage-header">🎵 Predict New Songs</div>', unsafe_allow_html=True)
    
    if not st.session_state.model_locked:
        st.error("⚠️ Please lock your model first!")
        if st.button("← Back to Training", key='back_to_train'):
            st.session_state.current_stage = 2
            st.rerun()
        return
    
    df_test = load_testing_data()
    
    st.markdown("""
    Your company has just received 6 unreleased songs. 
    Nobody knows how popular they will become yet.
    
    **Use your trained model to predict the next big hits!**
    
    Remember: We're using **new, unseen data** to test your model fairly.
    """)
    
    # Generate predictions
    predictions = make_predictions(
        df_test,
        st.session_state.locked_tempo_threshold,
        st.session_state.locked_energy_threshold
    )
    
    st.markdown("---")
    st.markdown("### Song Predictions")
    
    # Display song cards
    cols = st.columns(2)
    for idx, (_, row) in enumerate(df_test.iterrows()):
        with cols[idx % 2]:
            prediction = predictions[idx]
            pred_text = "✓ WILL BE A HIT" if prediction == 1 else "✗ Not a hit"
            pred_color = "#008445" if prediction == 1 else "#FFC857"
            
            st.markdown(f"""
            <div class='metric-card' style='border-left-color: {pred_color}'>
            <b>{row['Song']}</b><br>
            Tempo: {row['Tempo']} BPM<br>
            Energy: {row['Energy']}<br>
            <div style='color: {pred_color}; font-weight: bold; margin-top: 10px;'>
            Prediction: {pred_text}
            </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### Review Your Predictions")
    
    if st.checkbox("📋 Show all predictions"):
        pred_df = df_test.copy()
        pred_df['Prediction'] = ['Hit' if p == 1 else 'Non-Hit' for p in predictions]
        pred_df = pred_df[['Song', 'Tempo', 'Energy', 'Prediction']]
        st.dataframe(pred_df, use_container_width=True)
    
    st.markdown("---")
    
    if st.button("🎬 Release the Songs!", key='submit_predictions'):
        st.session_state.submitted_predictions = predictions
        st.session_state.current_stage = 4
        st.rerun()


def stage_evaluate_model():
    """Stage 5: Evaluate Your Model"""
    st.markdown('<div class="stage-header">📈 Evaluate Your Model</div>', unsafe_allow_html=True)
    
    if st.session_state.submitted_predictions is None:
        st.error("⚠️ Please submit your predictions first!")
        if st.button("← Back to Predictions", key='back_to_pred'):
            st.session_state.current_stage = 3
            st.rerun()
        return
    
    df_test = load_testing_data()
    actual = df_test['Hit'].values
    predictions = st.session_state.submitted_predictions
    
    # Calculate testing accuracy
    testing_accuracy = calculate_accuracy(predictions, actual)
    st.session_state.testing_accuracy = testing_accuracy
    
    cm_test = calculate_confusion_matrix(predictions, actual)
    
    st.markdown("""
    **The songs have been released!** Let's see how your model performed 
    on new data it has never seen before.
    """)
    
    st.markdown("---")
    st.markdown("### Results")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Training Accuracy", f"{st.session_state.training_accuracy:.1f}%")
    with col2:
        st.metric("Testing Accuracy", f"{testing_accuracy:.1f}%")
    with col3:
        correct = cm_test['TP'] + cm_test['TN']
        st.metric("Correct Predictions", correct)
    with col4:
        incorrect = cm_test['FP'] + cm_test['FN']
        st.metric("Incorrect Predictions", incorrect)
    
    st.markdown("---")
    st.markdown("### Performance Comparison")
    
    col1, col2 = st.columns(2)
    with col1:
        fig = create_accuracy_comparison_chart(
            st.session_state.training_accuracy,
            testing_accuracy
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig_cm = create_confusion_matrix_chart(cm_test, 'Testing Confusion Matrix')
        st.plotly_chart(fig_cm, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Detailed Results")

    
    # Detailed song results
    st.markdown("#### Individual Song Results")
    for idx, (_, row) in enumerate(df_test.iterrows()):
        pred = predictions[idx]
        actual_val = actual[idx]
        correct = pred == actual_val
        
        status = "✓ Correct" if correct else "✗ Incorrect"
        emoji = "🎉" if correct else "❌"
        
        pred_text = "Hit" if pred == 1 else "Non-Hit"
        actual_text = "Hit" if actual_val == 1 else "Non-Hit"
        
        st.markdown(f"{emoji} **{row['Song']}**")
        st.write(f"- Your prediction: {pred_text}")
        st.write(f"- Actual result: {actual_text}")
        st.write(f"- Status: {status}")
        st.write("")
    
    st.markdown("---")
    st.markdown("### Understanding Your Results")
    
    st.markdown("""
    **Why did your training and testing accuracy differ?**
    
    - **Training data:** Your model was optimized on these songs, so it usually performs well.
    - **Testing data:** New, unseen songs test whether your model generalizes to new situations.
    - **The difference:** Shows whether your model learned general patterns or just memorized.
    """)
    
    if abs(st.session_state.training_accuracy - testing_accuracy) > 20:
        st.info("""
        💡 **Large difference noticed!** When a model performs much better on 
        training data than testing data, it might be **overfitting** - 
        learning training data details rather than general patterns.
        """)
    
    st.markdown("---")
    st.markdown("### Reflect on Your Model")
    
    st.markdown("**What additional information could help improve predictions?**")
    
    additional_features = st.multiselect(
        "Select features that could help:",
        [
            "Artist popularity",
            "Music genre",
            "Social media trends",
            "Marketing budget",
            "Song duration",
            "Danceability",
            "Release date",
            "Listener preferences"
        ],
        key='additional_features'
    )
    
    if additional_features:
        st.session_state.reflection_response = additional_features
        st.success(f"Great thinking! You selected: {', '.join(additional_features)}")
    
    st.markdown("---")
    
    if st.button("🤖 Compare with AI Model", key='go_to_ai'):
        st.session_state.current_stage = 5
        st.rerun()


def stage_ai_comparison():
    """Stage 6: AI vs. Human Challenge"""
    st.markdown('<div class="stage-header">🤖 AI vs. Human Challenge</div>', unsafe_allow_html=True)
    
    if st.session_state.testing_accuracy is None:
        st.error("⚠️ Please complete the evaluation first!")
        if st.button("← Back to Evaluation", key='back_to_eval'):
            st.session_state.current_stage = 4
            st.rerun()
        return
    
    df_train = load_training_data()
    df_test = load_testing_data()
    
    st.markdown("""
    Now let's see how an actual machine learning algorithm performs on the same task.
    
    We'll train a **Decision Tree** model - an AI that automatically learns rules 
    by finding useful ways to divide the data.
    """)
    
    # Train decision tree if not already done
    if not st.session_state.ai_model_trained:
        X_train = df_train[['Tempo', 'Energy']].values
        y_train = df_train['Hit'].values
        
        model = DecisionTreeClassifier(max_depth=2, random_state=42)
        model.fit(X_train, y_train)
        
        # Get training predictions
        ai_train_pred = model.predict(X_train)
        ai_train_accuracy = calculate_accuracy(ai_train_pred, y_train)
        
        # Get testing predictions
        X_test = df_test[['Tempo', 'Energy']].values
        y_test = df_test['Hit'].values
        ai_test_pred = model.predict(X_test)
        ai_test_accuracy = calculate_accuracy(ai_test_pred, y_test)
        
        st.session_state.ai_model_trained = True
        st.session_state.ai_train_accuracy = ai_train_accuracy
        st.session_state.ai_test_accuracy = ai_test_accuracy
        st.session_state.ai_predictions = ai_test_pred
    
    st.markdown("---")
    st.markdown("### Comparison Results")
    
    fig = create_ai_comparison_chart(
        st.session_state.training_accuracy,
        st.session_state.testing_accuracy,
        st.session_state.ai_train_accuracy,
        st.session_state.ai_test_accuracy
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Head-to-Head Comparison")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Your Model**")
        st.metric("Training", f"{st.session_state.training_accuracy:.1f}%")
        st.metric("Testing", f"{st.session_state.testing_accuracy:.1f}%")
    
    with col2:
        st.markdown("**AI Model (Decision Tree)**")
        st.metric("Training", f"{st.session_state.ai_train_accuracy:.1f}%")
        st.metric("Testing", f"{st.session_state.ai_test_accuracy:.1f}%")
    
    with col3:
        st.markdown("**Winner**")
        if st.session_state.testing_accuracy > st.session_state.ai_test_accuracy:
            st.success("🏆 You won!")
        elif st.session_state.testing_accuracy < st.session_state.ai_test_accuracy:
            st.info("🤖 AI won!")
        else:
            st.warning("🤝 Tie!")
    
    st.markdown("---")
    st.markdown("### Understanding Decision Trees")
    
    st.markdown("""
    A decision tree learns rules automatically by:
    1. Finding the best feature to split on (Tempo or Energy)
    2. Finding the best threshold value
    3. Repeating until it can't improve further
    
    In this case, the decision tree learned rules similar to what you created manually!
    """)
    
    if st.checkbox("🔬 Show Behind the Code"):
        st.markdown("""
        ```python
        from sklearn.tree import DecisionTreeClassifier
        
        # Prepare training data
        X_train = df_train[['Tempo', 'Energy']]
        y_train = df_train['Hit']
        
        # Train the decision tree with max depth of 2
        # This keeps it simple and interpretable
        model = DecisionTreeClassifier(
            max_depth=2,          # Maximum splits
            random_state=42       # For reproducibility
        )
        model.fit(X_train, y_train)
        
        # Make predictions on testing data
        # (Data the model has never seen before)
        predictions = model.predict(X_test)
        ```
        """)
    
    st.markdown("---")
    
    if st.button("📚 Discover Data Science", key='go_to_ds'):
        st.session_state.current_stage = 6
        st.rerun()




def stage_discover_data_science():
    """Stage 7: Discover Data Science"""
    st.markdown('<div class="stage-header">🚀 You Just Thought Like a Data Scientist!</div>', unsafe_allow_html=True)
    
    st.markdown("""
    Congratulations! You just completed the entire data science workflow.
    Let's explore how data scientists work in the real world.
    """)
    
    st.markdown("---")
    st.markdown("### The Data Science Workflow")
    
    for item in DATA_SCIENCE_WORKFLOW:
        st.markdown(f"""
        **{item['step']}. {item['emoji']} {item['title']}**
        
        {item['description']}
        
        *{item['activity']}*
        """)
    
    st.markdown("---")
    st.markdown("### Where is Data Science Used?")
    
    for item in CAREER_EXAMPLES:
        with st.expander(f"{item['emoji']} {item['field']}"):
            st.write(item['example'])
    
    st.markdown("---")
    st.markdown("### Your Final Score")
    
    # Calculate final score
    exploration_complete = bool(st.session_state.exploration_answers)
    reflection_complete = bool(st.session_state.reflection_response)
    
    final_score = calculate_score(
        exploration_complete,
        st.session_state.training_accuracy,
        st.session_state.testing_accuracy or 0,
        reflection_complete
    )
    st.session_state.final_score = final_score
    
    # Determine achievements
    achievements = determine_achievements(
        exploration_complete,
        st.session_state.training_accuracy,
        st.session_state.testing_accuracy or 0,
        st.session_state.ai_model_trained
    )
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div style='text-align: center; font-size: 3em; color: #008445;'>
        {final_score}
        </div>
        <div style='text-align: center; font-size: 1.2em; font-weight: bold;'>
        / 100 points
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### Your Achievements")
        for ach_key, ach_data in ACHIEVEMENTS.items():
            if achievements[ach_key]:
                st.markdown(f'<div class="achievement-badge">{ach_data["emoji"]} {ach_data["name"]}</div>', 
                           unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### Scorecard")
    
    scorecard_data = {
        'Category': ['Data Exploration', 'Training Accuracy', 'Testing Accuracy', 'Reflection Activity', 'TOTAL'],
        'Points Earned': [
            15 if exploration_complete else 0,
            int((st.session_state.training_accuracy / 100) * 25),
            int(((st.session_state.testing_accuracy or 0) / 100) * 50),
            10 if reflection_complete else 0,
            final_score
        ],
        'Points Possible': [15, 25, 50, 10, 100]
    }
    
    scorecard_df = pd.DataFrame(scorecard_data)
    st.dataframe(scorecard_df, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Start Your Data Science Journey at Cuesta College")
    
    st.markdown("""
    Cuesta College's Associate of Science in Data Science provides a foundation in 
    mathematics, statistics, computer science, and data analysis. The program is 
    designed primarily to prepare students for transfer to a four-year university 
    while developing foundational skills for future careers in data science and related fields.
    """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if URLS['data_science_program']:
            st.link_button("📚 Data Science Program", URLS['data_science_program'])
    with col2:
        if URLS['admissions']:
            st.link_button("🎓 Admissions", URLS['admissions'])
    with col3:
        if URLS['cuesta_home']:
            st.link_button("🏫 Cuesta College", URLS['cuesta_home'])
    
    st.markdown("---")
    
    if st.button("🎮 Play Again!", key='play_again_confirm'):
        st.session_state.current_stage = 7
        
        # Show confirmation
        if st.session_state.current_stage == 7:
            if st.button("✓ Yes, reset everything", key='confirm_reset'):
                # Reset all session state
                for key in list(st.session_state.keys()):
                    if key not in ['instructor_mode']:
                        del st.session_state[key]
                st.session_state.current_stage = 0
                st.rerun()


def show_instructor_mode():
    """Display instructor mode information."""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🏫 Instructor Mode")
    
    with st.sidebar.expander("📋 Lesson Plan"):
        st.markdown("**Suggested 30-Minute Schedule:**")
        for activity, time in INSTRUCTOR_GUIDE['schedule']:
            st.write(f"- {activity}: {time}")
    
    with st.sidebar.expander("🎯 Learning Objectives"):
        for obj in INSTRUCTOR_GUIDE['learning_objectives']:
            st.write(f"✓ {obj}")
    
    with st.sidebar.expander("❓ Discussion Questions"):
        for q in INSTRUCTOR_GUIDE['discussion_questions']:
            st.write(f"• {q}")
    
    with st.sidebar.expander("💡 Tips"):
        st.markdown(f"""
        **Optimal Thresholds:** {INSTRUCTOR_GUIDE['optimal_thresholds']['tempo']} tempo, {INSTRUCTOR_GUIDE['optimal_thresholds']['energy']} energy
        
        **Expected Results:** With optimal settings, training accuracy should be 100%.
        """)


def main():
    """Main application logic."""
    initialize_session_state()
    
    # Header
    st.markdown(f"""
    <style>
    .header {{
        background: linear-gradient(90deg, #008445 0%, #004422 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
    }}
    </style>
    <div class='header'>
    <h1>🎵 {APP_TITLE}</h1>
    <p>{APP_SUBTITLE}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.markdown("### 🗂️ Navigation")
    
    stages = [
        "Welcome",
        "Explore Data",
        "Train Model",
        "Predict Songs",
        "Evaluate Model",
        "AI Challenge",
        "Data Science"
    ]
    
    # Progress bar
    progress = st.sidebar.progress(st.session_state.current_stage / 6)
    st.sidebar.markdown(f"**Stage {st.session_state.current_stage + 1} of 7:** {stages[st.session_state.current_stage]}")
    
    # Instructor toggle
    instructor = st.sidebar.checkbox("🏫 Instructor Mode", value=st.session_state.instructor_mode)
    st.session_state.instructor_mode = instructor
    
    if instructor:
        show_instructor_mode()
    
    st.sidebar.markdown("---")
    
    # Render current stage
    if st.session_state.current_stage == 0:
        stage_welcome()
    elif st.session_state.current_stage == 1:
        stage_explore_data()
    elif st.session_state.current_stage == 2:
        stage_train_model()
    elif st.session_state.current_stage == 3:
        stage_predict_songs()
    elif st.session_state.current_stage == 4:
        stage_evaluate_model()
    elif st.session_state.current_stage == 5:
        stage_ai_comparison()
    elif st.session_state.current_stage == 6:
        stage_discover_data_science()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class='footer'>
    Cuesta College | Mathematics & Computer Science Division | High School STEM Day
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()

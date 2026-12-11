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

# Custom CSS for modern, engaging design
st.markdown("""
<style>
    /* Main styling */
    :root {
        --primary: #008445;
        --primary-dark: #004422;
        --accent: #FFC857;
        --success: #00AA55;
        --warning: #FF6B6B;
        --light: #F4F6F5;
    }
    
    /* Metric card - modern design */
    .metric-card {
        background: linear-gradient(135deg, #F4F6F5 0%, #E8F0ED 100%);
        padding: 20px;
        border-radius: 12px;
        border: 2px solid #008445;
        border-left: 5px solid #008445;
        margin: 12px 0;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0, 132, 69, 0.1);
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 16px rgba(0, 132, 69, 0.2);
    }
    
    /* Stage header - gradient and bold */
    .stage-header {
        background: linear-gradient(90deg, #008445 0%, #004422 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        margin: 20px 0;
        font-size: 2.2em;
        font-weight: 900;
        letter-spacing: -0.5px;
        box-shadow: 0 4px 12px rgba(0, 132, 69, 0.2);
    }
    
    /* Achievement badge - polished design */
    .achievement-badge {
        display: inline-block;
        background: linear-gradient(135deg, #008445 0%, #004422 100%);
        color: white;
        padding: 12px 24px;
        border-radius: 25px;
        margin: 8px;
        font-weight: 700;
        font-size: 1.05em;
        box-shadow: 0 4px 12px rgba(0, 132, 69, 0.3);
        transition: all 0.3s ease;
        border: 2px solid white;
    }
    
    .achievement-badge:hover {
        transform: scale(1.08);
        box-shadow: 0 6px 16px rgba(0, 132, 69, 0.4);
    }
    
    /* Info box - important messages */
    .info-box {
        background-color: #E8F5E9;
        border-left: 5px solid #00AA55;
        padding: 16px;
        border-radius: 8px;
        margin: 15px 0;
    }
    
    /* Warning/challenge box */
    .challenge-box {
        background: linear-gradient(135deg, #FFF8E1 0%, #FFFBF0 100%);
        border-left: 5px solid #FFC857;
        padding: 16px;
        border-radius: 8px;
        margin: 15px 0;
        font-weight: 500;
    }
    
    /* Button styling - more prominent */
    .stButton > button {
        background: linear-gradient(90deg, #008445 0%, #004422 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 600;
        font-size: 1.1em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 8px rgba(0, 132, 69, 0.2);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(0, 132, 69, 0.4);
    }
    
    /* Song card - visually appealing */
    .song-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #F9F9F9 100%);
        border: 2px solid #E0E0E0;
        border-radius: 12px;
        padding: 18px;
        margin: 12px 0;
        transition: all 0.3s ease;
    }
    
    .song-card:hover {
        border-color: #008445;
        box-shadow: 0 6px 20px rgba(0, 132, 69, 0.15);
    }
    
    .song-title {
        font-size: 1.3em;
        font-weight: 700;
        color: #333;
        margin-bottom: 8px;
    }
    
    .song-stats {
        font-size: 0.95em;
        color: #666;
        margin: 6px 0;
    }
    
    .prediction-hit {
        color: #00AA55;
        font-weight: 700;
        margin-top: 10px;
        font-size: 1.1em;
    }
    
    .prediction-miss {
        color: #FF6B6B;
        font-weight: 700;
        margin-top: 10px;
        font-size: 1.1em;
    }
    
    /* Progress indicator */
    .progress-step {
        display: inline-block;
        background: #E0E0E0;
        color: #333;
        padding: 10px 15px;
        border-radius: 20px;
        margin: 5px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .progress-step.active {
        background: linear-gradient(90deg, #008445 0%, #004422 100%);
        color: white;
        transform: scale(1.05);
    }
    
    /* Comparison cards */
    .comparison-card {
        background: linear-gradient(135deg, #F4F6F5 0%, #E8F0ED 100%);
        border-radius: 12px;
        padding: 20px;
        margin: 15px 0;
        text-align: center;
        border: 2px solid #008445;
    }
    
    .comparison-card h3 {
        color: #008445;
        font-weight: 700;
        margin-bottom: 12px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        margin-top: 40px;
        padding-top: 20px;
        border-top: 1px solid #ddd;
        font-size: 0.9em;
        color: #666;
    }
    
    /* Callout - emphasis */
    .callout {
        background: linear-gradient(135deg, #E3F2FD 0%, #F3E5F5 100%);
        border-left: 5px solid #008445;
        padding: 16px;
        border-radius: 8px;
        margin: 15px 0;
        font-size: 1.05em;
        font-weight: 500;
    }
    
    /* Visual separator with emoji */
    .section-divider {
        text-align: center;
        margin: 25px 0;
        font-size: 2em;
        opacity: 0.6;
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
    
    # Quick hook
    st.markdown("""
    <div class="challenge-box">
    <strong>🎯 Your Mission:</strong> Can YOU predict which songs will become hits better than AI?
    </div>
    """, unsafe_allow_html=True)
    
    # Two column layout for learning
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
        <strong>📊 What You'll Do</strong><br>
        • Explore music data<br>
        • Build your prediction rules<br>
        • Test on new songs<br>
        • Battle an AI model
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
        <strong>⏱️ Time & Competition</strong><br>
        • 25-30 minute challenge<br>
        • Independent sessions<br>
        • Earn achievement badges<br>
        • Compete for top score
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">✨</div>', unsafe_allow_html=True)
    
    # Team name input - simplified
    st.markdown("**🎤 Choose Your Team Name** _(optional)_")
    team_nickname = st.text_input(
        "Team Name:",
        value=st.session_state.team_nickname,
        key='nickname_input',
        placeholder="e.g., The Data Detectives"
    )
    st.session_state.team_nickname = team_nickname
    
    st.markdown('<div class="section-divider">🚀</div>', unsafe_allow_html=True)
    
    # Big call-to-action button
    if st.button("🎬 START THE CHALLENGE", key='welcome_start', use_container_width=True):
        st.session_state.current_stage = 1
        st.rerun()




def stage_explore_data():
    """Stage 2: Explore the Data"""
    st.markdown('<div class="stage-header">📊 Explore the Data</div>', unsafe_allow_html=True)
    
    df_train = load_training_data()
    
    st.markdown("""
    <div class="info-box">
    You have data about past songs and which ones became hits. 
    Your job: Find the patterns! 🔍
    </div>
    """, unsafe_allow_html=True)
    
    # Quick stats grid
    col1, col2, col3, col4, col5 = st.columns(5)
    
    hits = (df_train['Hit'] == 1).sum()
    non_hits = (df_train['Hit'] == 0).sum()
    avg_tempo = df_train['Tempo'].mean()
    avg_energy = df_train['Energy'].mean()
    
    with col1:
        st.markdown(f"""
        <div class="metric-card" style="text-align: center;">
        <div style="font-size: 2em; color: #008445;">🎵</div>
        <strong>{len(df_train)}</strong><br>
        <small>Total Songs</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card" style="text-align: center;">
        <div style="font-size: 2em; color: #00AA55;">✓</div>
        <strong>{hits}</strong><br>
        <small>Hits</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card" style="text-align: center;">
        <div style="font-size: 2em; color: #FF6B6B;">✗</div>
        <strong>{non_hits}</strong><br>
        <small>Non-Hits</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card" style="text-align: center;">
        <div style="font-size: 2em;">🎼</div>
        <strong>{avg_tempo:.0f}</strong><br>
        <small>Avg Tempo</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="metric-card" style="text-align: center;">
        <div style="font-size: 2em;">⚡</div>
        <strong>{avg_energy:.0f}</strong><br>
        <small>Avg Energy</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">📈</div>', unsafe_allow_html=True)
    
    # Visual explanation of features
    st.markdown("**Understanding Your Features:**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        🎼 **Tempo (BPM)**
        
        How fast the beat goes
        - Slower (60-100) = Chilled vibes
        - Faster (100-160) = Energetic beats
        """)
    
    with col2:
        st.markdown("""
        ⚡ **Energy (0-100)**
        
        How intense the song feels
        - Lower (0-50) = Calm & mellow
        - Higher (50-100) = Powerful & intense
        """)
    
    st.markdown('<div class="section-divider">🔍</div>', unsafe_allow_html=True)
    
    # Interactive chart
    st.markdown("**Interactive Chart:** Hover to explore individual songs")
    fig = create_data_exploration_scatter(df_train)
    st.plotly_chart(fig, use_container_width=True)
    
    # Data table (collapsed by default for less scrolling)
    with st.expander("📋 See all song data"):
        st.dataframe(df_train, use_container_width=True, hide_index=True)
    
    st.markdown('<div class="section-divider">❓</div>', unsafe_allow_html=True)
    
    # Reflection questions - quick style
    st.markdown("**Quick Questions:** (Help us know what you discovered)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        q1 = st.radio(
            "Do hits tend to have HIGH energy?",
            ["", "Yes! 🔥", "No, not really", "It depends"],
            key='q1',
            label_visibility="visible"
        )
    
    with col2:
        q2 = st.radio(
            "Does FAST tempo = hit songs?",
            ["", "Yes always", "No, not always", "Sometimes"],
            key='q2',
            label_visibility="visible"
        )
    
    q3 = st.radio(
        "Which matters MORE for hits?",
        ["", "Tempo speed 🎼", "Energy level ⚡", "Both equally 🤝"],
        key='q3',
        label_visibility="visible"
    )
    
    if q1 and q2 and q3:
        st.session_state.exploration_answers = {'q1': q1, 'q2': q2, 'q3': q3}
        st.markdown("""
        <div class="info-box">
        ✅ <strong>Great work!</strong> You're thinking like a data scientist! 🧠
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("→ Next: Train Your Model", key='explore_continue', use_container_width=True):
                st.session_state.current_stage = 2
                st.rerun()
    else:
        st.markdown("""
        <div class="challenge-box">
        👉 Answer all questions to unlock the next stage!
        </div>
        """, unsafe_allow_html=True)


def stage_train_model():
    """Stage 3: Train Your Model"""
    st.markdown('<div class="stage-header">🤖 Train Your Model</div>', unsafe_allow_html=True)
    
    df_train = load_training_data()
    
    st.markdown("""
    <div class="challenge-box">
    <strong>⚙️ Your Challenge:</strong> Adjust the sliders to find the perfect thresholds. 
    A song is a hit if BOTH conditions are true!
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.model_locked:
        st.markdown("""
        <div class="metric-card">
        <strong>🔒 Model Locked!</strong><br>
        Your rules are set. Ready to test on new songs? 🚀
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("🎼 Tempo Threshold", f"{st.session_state.locked_tempo_threshold} BPM")
        with col2:
            st.metric("⚡ Energy Threshold", f"{st.session_state.locked_energy_threshold}")
    else:
        st.markdown("**Adjust your decision rules:**")
        col1, col2 = st.columns(2)
        
        with col1:
            tempo = st.slider(
                "🎼 Minimum Tempo (BPM)",
                min_value=60,
                max_value=160,
                step=5,
                value=st.session_state.tempo_threshold,
                key='tempo_slider',
                help="Songs faster than this are more likely to be hits"
            )
            st.session_state.tempo_threshold = tempo
        
        with col2:
            energy = st.slider(
                "⚡ Minimum Energy",
                min_value=0,
                max_value=100,
                step=5,
                value=st.session_state.energy_threshold,
                key='energy_slider',
                help="Songs with more energy tend to be hits"
            )
            st.session_state.energy_threshold = energy
    
    # Calculate predictions and accuracy
    predictions = make_predictions(df_train, st.session_state.tempo_threshold, st.session_state.energy_threshold)
    actual = df_train['Hit'].values
    accuracy = calculate_accuracy(predictions, actual)
    st.session_state.training_accuracy = accuracy
    
    cm = calculate_confusion_matrix(predictions, actual)
    
    st.markdown('<div class="section-divider">📊</div>', unsafe_allow_html=True)
    
    # Decision rule display
    if not st.session_state.model_locked:
        st.markdown(f"""
        <div class="callout">
        <strong>Your Decision Rule:</strong><br>
        IF Tempo ≥ <strong style="color: #008445;">{st.session_state.tempo_threshold} BPM</strong> 
        AND Energy ≥ <strong style="color: #008445;">{st.session_state.energy_threshold}</strong> 
        THEN predict <strong style="color: #00AA55;">HIT ✓</strong>
        </div>
        """, unsafe_allow_html=True)
    
    # Visual chart
    fig = create_training_scatter(df_train, st.session_state.tempo_threshold, st.session_state.energy_threshold)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown('<div class="section-divider">🎯</div>', unsafe_allow_html=True)
    
    # Performance metrics - compact and visual
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        col1.metric("📈 Accuracy", f"{accuracy:.0f}%", delta=None)
    
    with col2:
        col2.metric("✓ Correct", cm['TP'] + cm['TN'], delta=None)
    
    with col3:
        col3.metric("✗ Incorrect", cm['FP'] + cm['FN'], delta=None)
    
    with col4:
        if accuracy == 100:
            st.markdown(f"""
            <div class="metric-card" style="text-align: center; border-left-color: #FFC857;">
            <div style="font-size: 2.5em;">🎉</div>
            <strong>PERFECT!</strong>
            </div>
            """, unsafe_allow_html=True)
            if not st.session_state.show_celebration:
                st.balloons()
                st.session_state.show_celebration = True
    
    # Confusion matrix
    with st.expander("📊 See detailed confusion matrix"):
        col1, col2 = st.columns(2)
        with col1:
            fig_cm = create_confusion_matrix_chart(cm, 'Your Confusion Matrix')
            st.plotly_chart(fig_cm, use_container_width=True)
        with col2:
            st.markdown(f"""
            **What This Means:**
            
            - ✓ True Positives (TP): **{cm['TP']}** - Correctly found hits
            - ✗ False Positives (FP): **{cm['FP']}** - False alarms
            - ✗ False Negatives (FN): **{cm['FN']}** - Missed hits
            - ✓ True Negatives (TN): **{cm['TN']}** - Correctly ruled out non-hits
            """)
    
    st.markdown('<div class="section-divider">🎬</div>', unsafe_allow_html=True)
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.session_state.model_locked:
            if st.button("🔄 Reset & Try Again", key='reset_model', use_container_width=True):
                st.session_state.tempo_threshold = 120
                st.session_state.energy_threshold = 75
                st.session_state.model_locked = False
                st.session_state.locked_tempo_threshold = None
                st.session_state.locked_energy_threshold = None
                st.session_state.show_celebration = False
                st.rerun()
    
    with col2:
        if not st.session_state.model_locked:
            if st.button("🔒 Lock In My Model", key='lock_model', use_container_width=True):
                st.session_state.locked_tempo_threshold = st.session_state.tempo_threshold
                st.session_state.locked_energy_threshold = st.session_state.energy_threshold
                st.session_state.model_locked = True
                st.success("✓ Model locked! Ready to test on new songs.")
                st.rerun()
    
    with col3:
        if st.session_state.model_locked:
            if st.button("🎵 Test New Songs →", key='go_to_predict', use_container_width=True):
                st.session_state.current_stage = 3
                st.rerun()


def stage_predict_songs():
    """Stage 4: Predict New Songs"""
    st.markdown('<div class="stage-header">🎵 Predict New Songs</div>', unsafe_allow_html=True)
    
    if not st.session_state.model_locked:
        st.error("⚠️ Please lock your model first!")
        if st.button("← Back to Training", key='back_to_train', use_container_width=True):
            st.session_state.current_stage = 2
            st.rerun()
        return
    
    df_test = load_testing_data()
    
    st.markdown("""
    <div class="challenge-box">
    <strong>🎯 New Challenge:</strong> Your company just discovered 6 unreleased songs. 
    Nobody knows if they'll be hits yet. <strong>Use your model to predict!</strong>
    </div>
    """, unsafe_allow_html=True)
    
    # Generate predictions
    predictions = make_predictions(
        df_test,
        st.session_state.locked_tempo_threshold,
        st.session_state.locked_energy_threshold
    )
    
    st.markdown('<div class="section-divider">🎬</div>', unsafe_allow_html=True)
    
    # Song prediction cards
    cols = st.columns(2)
    for idx, (_, row) in enumerate(df_test.iterrows()):
        with cols[idx % 2]:
            prediction = predictions[idx]
            pred_text = "WILL BE A HIT ✓" if prediction == 1 else "Not a hit"
            pred_emoji = "🎉" if prediction == 1 else "❌"
            pred_color = "#00AA55" if prediction == 1 else "#FF6B6B"
            
            st.markdown(f"""
            <div class="song-card">
            <div class="song-title">{pred_emoji} {row['Song']}</div>
            <div class="song-stats">🎼 Tempo: <strong>{row['Tempo']} BPM</strong></div>
            <div class="song-stats">⚡ Energy: <strong>{row['Energy']}</strong></div>
            <div class="prediction-{'hit' if prediction == 1 else 'miss'}" style="color: {pred_color};">
            → {pred_text}
            </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">📋</div>', unsafe_allow_html=True)
    
    # Data table (expandable)
    with st.expander("📊 View prediction details"):
        pred_df = df_test.copy()
        pred_df['Your Prediction'] = ['🎉 HIT' if p == 1 else '❌ Not Hit' for p in predictions]
        pred_df = pred_df[['Song', 'Tempo', 'Energy', 'Your Prediction']]
        st.dataframe(pred_df, use_container_width=True, hide_index=True)
    
    st.markdown('<div class="section-divider">🚀</div>', unsafe_allow_html=True)
    
    # Action button
    if st.button("🎬 Release the Songs! (See Results)", key='submit_predictions', use_container_width=True):
        st.session_state.submitted_predictions = predictions
        st.session_state.current_stage = 4
        st.rerun()


def stage_evaluate_model():
    """Stage 5: Evaluate Your Model"""
    st.markdown('<div class="stage-header">📈 Evaluate Your Model</div>', unsafe_allow_html=True)
    
    if st.session_state.submitted_predictions is None:
        st.error("⚠️ Please submit your predictions first!")
        if st.button("← Back to Predictions", key='back_to_pred', use_container_width=True):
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
    <div class="info-box">
    <strong>🎬 The songs have been released!</strong><br>
    Here's how your model performed on completely new data it never saw before...
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">🏆</div>', unsafe_allow_html=True)
    
    # Comparison metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        col1.metric("📚 Training Accuracy", f"{st.session_state.training_accuracy:.0f}%")
    
    with col2:
        col2.metric("🧪 Testing Accuracy", f"{testing_accuracy:.0f}%")
    
    with col3:
        col3.metric("✓ Correct", cm_test['TP'] + cm_test['TN'])
    
    with col4:
        col4.metric("✗ Incorrect", cm_test['FP'] + cm_test['FN'])
    
    st.markdown('<div class="section-divider">📊</div>', unsafe_allow_html=True)
    
    # Visual comparison
    col1, col2 = st.columns(2)
    
    with col1:
        fig = create_accuracy_comparison_chart(
            st.session_state.training_accuracy,
            testing_accuracy
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig_cm = create_confusion_matrix_chart(cm_test, 'Your Testing Results')
        st.plotly_chart(fig_cm, use_container_width=True)
    
    st.markdown('<div class="section-divider">🎵</div>', unsafe_allow_html=True)
    
    # Individual song results
    st.markdown("**Song-by-Song Breakdown:**")
    
    cols = st.columns(2)
    for idx, (_, row) in enumerate(df_test.iterrows()):
        pred = predictions[idx]
        actual_val = actual[idx]
        correct = pred == actual_val
        
        status_emoji = "🎉" if correct else "❌"
        status_text = "Correct!" if correct else "Incorrect"
        pred_text = "Hit" if pred == 1 else "Not Hit"
        actual_text = "Hit" if actual_val == 1 else "Not Hit"
        
        with cols[idx % 2]:
            st.markdown(f"""
            <div class="song-card">
            <div class="song-title">{status_emoji} {row['Song']}</div>
            <div class="song-stats">Your prediction: <strong>{pred_text}</strong></div>
            <div class="song-stats">Actual result: <strong>{actual_text}</strong></div>
            <div class="song-stats" style="margin-top: 10px; color: {'#00AA55' if correct else '#FF6B6B'}; font-weight: bold;">
            {status_text}
            </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">💡</div>', unsafe_allow_html=True)
    
    # Learning explanation
    with st.expander("📚 Why did training and testing accuracy differ?"):
        st.markdown(f"""
        **Training Accuracy:** {st.session_state.training_accuracy:.0f}%  
        **Testing Accuracy:** {testing_accuracy:.0f}%  
        **Difference:** {abs(st.session_state.training_accuracy - testing_accuracy):.0f}%
        
        ---
        
        When you train a model on data, it learns to recognize patterns in THAT specific data. 
        But does it learn GENERAL patterns that work on new data?
        
        - **Large difference?** Your model might be **overfitting** - memorizing details instead of learning patterns
        - **Similar accuracy?** Your model learned REAL patterns that generalize! 🎯
        """)
    
    if abs(st.session_state.training_accuracy - testing_accuracy) > 20:
        st.markdown("""
        <div class="challenge-box">
        💡 <strong>Overfitting detected!</strong> Your model performs much better on training data. 
        This means it learned specific details rather than general patterns.
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">🧠</div>', unsafe_allow_html=True)
    
    # Reflection
    st.markdown("**What features could improve predictions?** _(Choose what you think would help most)_")
    
    additional_features = st.multiselect(
        "Additional features that could help:",
        [
            "🎤 Artist's past hit rate",
            "🎸 Musical genre",
            "📱 Social media buzz",
            "💰 Marketing budget",
            "⏱️ Song duration",
            "💃 Danceability",
            "📅 Release date timing",
            "👥 Listener demographics"
        ],
        key='additional_features'
    )
    
    if additional_features:
        st.session_state.reflection_response = additional_features
        st.markdown(f"""
        <div class="info-box">
        ✅ <strong>Smart thinking!</strong> You selected: {len(additional_features)} feature(s)
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">🤖</div>', unsafe_allow_html=True)
    
    # Next button
    if st.button("→ Compare with AI Model", key='go_to_ai', use_container_width=True):
        st.session_state.current_stage = 5
        st.rerun()


def stage_ai_comparison():
    """Stage 6: AI vs. Human Challenge"""
    st.markdown('<div class="stage-header">🤖 You vs. AI Challenge</div>', unsafe_allow_html=True)
    
    if st.session_state.testing_accuracy is None:
        st.error("⚠️ Please complete the evaluation first!")
        if st.button("← Back to Evaluation", key='back_to_eval', use_container_width=True):
            st.session_state.current_stage = 4
            st.rerun()
        return
    
    df_train = load_training_data()
    df_test = load_testing_data()
    
    st.markdown("""
    <div class="challenge-box">
    <strong>🎯 The Final Showdown:</strong> Let's see how an AI algorithm performs on the same task. 
    Can your model beat machine learning? 🏆
    </div>
    """, unsafe_allow_html=True)
    
    # Train decision tree if not already done
    if not st.session_state.ai_model_trained:
        with st.spinner("🤖 Training AI model..."):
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
    
    st.markdown('<div class="section-divider">📊</div>', unsafe_allow_html=True)
    
    # Visual comparison chart
    fig = create_ai_comparison_chart(
        st.session_state.training_accuracy,
        st.session_state.testing_accuracy,
        st.session_state.ai_train_accuracy,
        st.session_state.ai_test_accuracy
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown('<div class="section-divider">🏆</div>', unsafe_allow_html=True)
    
    # Head-to-head comparison cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="comparison-card">
        <h3>👨‍💼 Your Model</h3>
        📚 Training: <strong>{:.0f}%</strong><br>
        🧪 Testing: <strong>{:.0f}%</strong>
        </div>
        """.format(st.session_state.training_accuracy, st.session_state.testing_accuracy), 
        unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="comparison-card">
        <h3>🤖 AI Model (Decision Tree)</h3>
        📚 Training: <strong>{:.0f}%</strong><br>
        🧪 Testing: <strong>{:.0f}%</strong>
        </div>
        """.format(st.session_state.ai_train_accuracy, st.session_state.ai_test_accuracy), 
        unsafe_allow_html=True)
    
    with col3:
        if st.session_state.testing_accuracy > st.session_state.ai_test_accuracy:
            st.markdown("""
            <div class="metric-card" style="text-align: center; border-left-color: #FFC857; background: linear-gradient(135deg, #FFFBF0 0%, #FFF8E1 100%);">
            <div style="font-size: 2em;">🏆</div>
            <strong>YOU WON!</strong><br>
            <small>Humans: {:.0f}%<br>AI: {:.0f}%</small>
            </div>
            """.format(st.session_state.testing_accuracy, st.session_state.ai_test_accuracy), 
            unsafe_allow_html=True)
        elif st.session_state.testing_accuracy < st.session_state.ai_test_accuracy:
            st.markdown("""
            <div class="metric-card" style="text-align: center; border-left-color: #008445;">
            <div style="font-size: 2em;">🤖</div>
            <strong>AI WON!</strong><br>
            <small>AI: {:.0f}%<br>Humans: {:.0f}%</small>
            </div>
            """.format(st.session_state.ai_test_accuracy, st.session_state.testing_accuracy), 
            unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="metric-card" style="text-align: center; border-left-color: #FFC857; background: linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 100%);">
            <div style="font-size: 2em;">🤝</div>
            <strong>TIE!</strong><br>
            <small>Both: {:.0f}%</small>
            </div>
            """.format(st.session_state.testing_accuracy), 
            unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">🧠</div>', unsafe_allow_html=True)
    
    # How decision trees work
    with st.expander("💡 How does a Decision Tree learn?"):
        st.markdown("""
        A **Decision Tree** is like a flowchart:
        
        1. **Finds the best question:** "Is Tempo ≥ 115?"
        2. **Splits the data:** Some songs go left, some go right
        3. **Repeats:** For each group, asks another question: "Is Energy ≥ 68?"
        4. **Makes predictions:** Based on which group songs end up in
        
        The cool part? The algorithm automatically finds these thresholds by trying many options. 
        You did this manually! That's the data science mindset. 🎯
        """)
    
    with st.expander("👨‍💻 See the Python code"):
        st.markdown("""
        ```python
        from sklearn.tree import DecisionTreeClassifier
        
        # Prepare training data
        X_train = df_train[['Tempo', 'Energy']]
        y_train = df_train['Hit']
        
        # Create and train the model
        model = DecisionTreeClassifier(
            max_depth=2,          # Keep it simple & interpretable
            random_state=42       # Same results every time
        )
        model.fit(X_train, y_train)
        
        # Make predictions on NEW songs
        predictions = model.predict(X_test)
        ```
        """)
    
    st.markdown('<div class="section-divider">🚀</div>', unsafe_allow_html=True)
    
    # Final button
    if st.button("→ Discover Your Data Science Journey", key='go_to_ds', use_container_width=True):
        st.session_state.current_stage = 6
        st.rerun()




def stage_discover_data_science():
    """Stage 7: Discover Data Science"""
    st.markdown('<div class="stage-header">🚀 You Just Became a Data Scientist!</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    You completed the entire data science workflow. That's what real data scientists do every day!
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-divider">📚</div>', unsafe_allow_html=True)
    
    # Data science workflow with visuals
    st.markdown("**The Data Science Workflow You Just Followed:**")
    
    for item in DATA_SCIENCE_WORKFLOW:
        st.markdown(f"""
        {item['emoji']} **{item['step']}. {item['title']}**  
        {item['description']}  
        *You: {item['activity']}*
        """)
    
    st.markdown('<div class="section-divider">🌍</div>', unsafe_allow_html=True)
    
    # Career exploration
    st.markdown("**Where Data Science is Used in the REAL WORLD:**")
    
    for item in CAREER_EXAMPLES:
        with st.expander(f"{item['emoji']} {item['field']}"):
            st.write(item['example'])
    
    st.markdown('<div class="section-divider">🏆</div>', unsafe_allow_html=True)
    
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
    
    # Score display
    st.markdown("**Your Final Score:**")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div style='text-align: center; background: linear-gradient(135deg, #E8F0ED 0%, #F4F6F5 100%); 
                    border: 3px solid #008445; border-radius: 15px; padding: 30px; margin: 20px 0;'>
        <div style='font-size: 4em; color: #008445; font-weight: 900;'>
        {final_score}
        </div>
        <div style='font-size: 1.2em; color: #333; font-weight: 600;'>
        / 100 Points
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("**🏅 Your Achievements:**")
        achievement_count = 0
        for ach_key, ach_data in ACHIEVEMENTS.items():
            if achievements[ach_key]:
                achievement_count += 1
                st.markdown(f'<div class="achievement-badge">{ach_data["emoji"]} {ach_data["name"]}</div>', 
                           unsafe_allow_html=True)
        
        if achievement_count == 0:
            st.markdown("_Keep playing to unlock achievements!_")
    
    st.markdown('<div class="section-divider">📋</div>', unsafe_allow_html=True)
    
    # Detailed scorecard
    with st.expander("📊 See your detailed scorecard"):
        scorecard_data = {
            'Category': [
                '🔍 Data Exploration',
                '📚 Training Accuracy',
                '🧪 Testing Accuracy',
                '💭 Reflection Activity',
                '🎯 TOTAL SCORE'
            ],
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
        st.dataframe(scorecard_df, use_container_width=True, hide_index=True)
    
    st.markdown('<div class="section-divider">🎓</div>', unsafe_allow_html=True)
    
    # Cuesta College call-to-action
    st.markdown("**Start Your Data Science Journey at Cuesta College** 📚")
    
    st.markdown("""
    Cuesta College's **Associate of Science in Data Science** teaches you:
    
    - 📊 Statistics and probability
    - 💻 Programming and databases  
    - 🤖 Machine learning and AI
    - 📈 Data analysis and visualization
    
    Designed to prepare you for university transfer AND real-world data science careers!
    """)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if URLS['data_science_program']:
            st.link_button("📚 Data Science Program", URLS['data_science_program'])
    with col2:
        if URLS['admissions']:
            st.link_button("🎓 Admissions", URLS['admissions'])
    with col3:
        if URLS['cuesta_home']:
            st.link_button("🏫 Cuesta Home", URLS['cuesta_home'])
    with col4:
        st.markdown("")
    
    st.markdown('<div class="section-divider">🎮</div>', unsafe_allow_html=True)
    
    # Reset button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🎮 Play Again!", key='play_again', use_container_width=True):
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
    
    # Animated header
    st.markdown(f"""
    <style>
    .header {{
        background: linear-gradient(135deg, #008445 0%, #004422 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 25px;
        box-shadow: 0 8px 24px rgba(0, 132, 69, 0.3);
    }}
    .header h1 {{
        margin: 0;
        font-size: 2.8em;
        font-weight: 900;
        letter-spacing: -1px;
    }}
    .header p {{
        margin: 10px 0 0 0;
        font-size: 1.1em;
        opacity: 0.95;
    }}
    </style>
    <div class='header'>
    <h1>🎵 {APP_TITLE}</h1>
    <p>{APP_SUBTITLE}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown("""
    <style>
    .sidebar-header {
        font-size: 1.2em;
        font-weight: 700;
        color: #008445;
        margin-bottom: 15px;
    }
    </style>
    <div class="sidebar-header">📍 Navigation</div>
    """, unsafe_allow_html=True)
    
    stages = [
        "🎯 Welcome",
        "📊 Explore Data",
        "🤖 Train Model",
        "🎵 Predict Songs",
        "📈 Evaluate",
        "🤖 AI Challenge",
        "🚀 Finish"
    ]
    
    # Progress visualization
    progress = st.sidebar.progress((st.session_state.current_stage + 1) / 7)
    stage_indicator = f"**Stage {st.session_state.current_stage + 1}/7** — {stages[st.session_state.current_stage]}"
    st.sidebar.markdown(stage_indicator)
    
    st.sidebar.markdown("---")
    
    # Instructor mode toggle
    instructor = st.sidebar.checkbox("🏫 Instructor Mode", value=st.session_state.instructor_mode)
    st.session_state.instructor_mode = instructor
    
    if instructor:
        show_instructor_mode()
    
    st.sidebar.markdown("---")
    
    # Quick stats if started
    if st.session_state.current_stage > 0:
        st.sidebar.markdown("**📊 Your Progress:**")
        
        if st.session_state.model_locked:
            st.sidebar.metric("Model Status", "🔒 Locked")
        
        if st.session_state.training_accuracy > 0:
            st.sidebar.metric("Training Score", f"{st.session_state.training_accuracy:.0f}%")
        
        if st.session_state.testing_accuracy is not None:
            st.sidebar.metric("Testing Score", f"{st.session_state.testing_accuracy:.0f}%")
        
        if st.session_state.final_score is not None:
            st.sidebar.markdown("""
            <div class="metric-card" style="text-align: center;">
            <div style="font-size: 2em; color: #008445;">🏆</div>
            <strong>Final Score</strong><br>
            {:.0f}/100
            </div>
            """.format(st.session_state.final_score), unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("*💡 Tip: Progress is saved as you go!*")
    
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
    <strong>🎓 Cuesta College</strong> | Mathematics & Computer Science Division | High School STEM Day
    <br>
    <small style="opacity: 0.7;">Think Like a Data Scientist • Make Real Predictions • Discover Your Future</small>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()

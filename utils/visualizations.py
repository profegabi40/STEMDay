"""
Visualization utilities for the Hit Song Challenge.

This module provides functions for creating interactive charts and
visual components using Plotly.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict


# Color palette matching Cuesta College branding
COLORS = {
    'primary_green': '#008445',
    'black': '#000000',
    'white': '#FFFFFF',
    'light_gray': '#F4F6F5',
    'gold_accent': '#FFC857',
    'hit': '#008445',  # Green for hits
    'non_hit': '#FFC857',  # Gold for non-hits
    'error': '#E74C3C',  # Red for errors
    'correct': '#27AE60'  # Green for correct predictions
}


def create_data_exploration_scatter(df: pd.DataFrame) -> go.Figure:
    """
    Create an interactive scatter plot showing tempo vs. energy colored by hit status.
    
    Args:
        df: DataFrame with columns 'Song', 'Tempo', 'Energy', 'Hit'
    
    Returns:
        Plotly Figure object
    """
    hits = df[df['Hit'] == 1]
    non_hits = df[df['Hit'] == 0]
    
    fig = go.Figure()
    
    # Add hit songs (circles, green)
    fig.add_trace(go.Scatter(
        x=hits['Tempo'],
        y=hits['Energy'],
        mode='markers',
        marker=dict(
            size=12,
            color=COLORS['hit'],
            symbol='circle',
            line=dict(width=2, color='white')
        ),
        name='Hit Songs (✓)',
        text=[f"<b>{song}</b><br>Tempo: {tempo} BPM<br>Energy: {energy}" 
              for song, tempo, energy in zip(hits['Song'], hits['Tempo'], hits['Energy'])],
        hovertemplate='%{text}<extra></extra>'
    ))
    
    # Add non-hit songs (diamonds, gold)
    fig.add_trace(go.Scatter(
        x=non_hits['Tempo'],
        y=non_hits['Energy'],
        mode='markers',
        marker=dict(
            size=12,
            color=COLORS['non_hit'],
            symbol='diamond',
            line=dict(width=2, color='white')
        ),
        name='Non-Hit Songs (✗)',
        text=[f"<b>{song}</b><br>Tempo: {tempo} BPM<br>Energy: {energy}" 
              for song, tempo, energy in zip(non_hits['Song'], non_hits['Tempo'], non_hits['Energy'])],
        hovertemplate='%{text}<extra></extra>'
    ))
    
    fig.update_layout(
        title='🎵 Explore the Data: Tempo vs. Energy',
        xaxis_title='Tempo (BPM)',
        yaxis_title='Energy Level',
        hovermode='closest',
        template='plotly_white',
        plot_bgcolor=COLORS['light_gray'],
        height=500,
        font=dict(size=12),
        legend=dict(x=0.02, y=0.98)
    )
    
    fig.update_xaxes(range=[60, 160], gridcolor='white', zeroline=False)
    fig.update_yaxes(range=[0, 100], gridcolor='white', zeroline=False)
    
    return fig


def create_training_scatter(
    df: pd.DataFrame,
    tempo_threshold: int,
    energy_threshold: int
) -> go.Figure:
    """
    Create an interactive scatter plot showing model training with decision boundaries.
    
    Args:
        df: DataFrame with columns 'Song', 'Tempo', 'Energy', 'Hit'
        tempo_threshold: Current minimum tempo threshold
        energy_threshold: Current minimum energy threshold
    
    Returns:
        Plotly Figure object
    """
    # Make predictions
    predictions = (
        (df['Tempo'] >= tempo_threshold) &
        (df['Energy'] >= energy_threshold)
    ).astype(int)
    
    # Identify errors
    errors = (predictions != df['Hit'])
    
    hits = df[df['Hit'] == 1]
    non_hits = df[df['Hit'] == 0]
    
    fig = go.Figure()
    
    # Add correct hit predictions (circles, green)
    correct_hits = df[(df['Hit'] == 1) & ~errors]
    fig.add_trace(go.Scatter(
        x=correct_hits['Tempo'],
        y=correct_hits['Energy'],
        mode='markers',
        marker=dict(
            size=14,
            color=COLORS['hit'],
            symbol='circle',
            line=dict(width=2, color='white')
        ),
        name='Correct Hits (✓)',
        text=[f"<b>{song}</b><br>Tempo: {tempo} BPM<br>Energy: {energy}<br>✓ Correct" 
              for song, tempo, energy in zip(correct_hits['Song'], correct_hits['Tempo'], correct_hits['Energy'])],
        hovertemplate='%{text}<extra></extra>'
    ))
    
    # Add correct non-hit predictions (diamonds, gold)
    correct_non_hits = df[(df['Hit'] == 0) & ~errors]
    fig.add_trace(go.Scatter(
        x=correct_non_hits['Tempo'],
        y=correct_non_hits['Energy'],
        mode='markers',
        marker=dict(
            size=14,
            color=COLORS['non_hit'],
            symbol='diamond',
            line=dict(width=2, color='white')
        ),
        name='Correct Non-Hits (✓)',
        text=[f"<b>{song}</b><br>Tempo: {tempo} BPM<br>Energy: {energy}<br>✓ Correct" 
              for song, tempo, energy in zip(correct_non_hits['Song'], correct_non_hits['Tempo'], correct_non_hits['Energy'])],
        hovertemplate='%{text}<extra></extra>'
    ))
    
    # Add errors (with red outline)
    error_data = df[errors]
    if len(error_data) > 0:
        fig.add_trace(go.Scatter(
            x=error_data['Tempo'],
            y=error_data['Energy'],
            mode='markers',
            marker=dict(
                size=14,
                color=['white' if hit else COLORS['non_hit'] for hit in error_data['Hit']],
                symbol=['circle' if hit else 'diamond' for hit in error_data['Hit']],
                line=dict(width=3, color=COLORS['error'])
            ),
            name='Incorrect Predictions (✗)',
            text=[f"<b>{song}</b><br>Tempo: {tempo} BPM<br>Energy: {energy}<br>✗ Error" 
                  for song, tempo, energy in zip(error_data['Song'], error_data['Tempo'], error_data['Energy'])],
            hovertemplate='%{text}<extra></extra>'
        ))
    
    # Add decision boundary lines
    fig.add_vline(
        x=tempo_threshold,
        line_dash='dash',
        line_color=COLORS['black'],
        line_width=2,
        annotation_text=f'Tempo Threshold<br>{tempo_threshold} BPM',
        annotation_position='top right',
        annotation_font_size=10
    )
    
    fig.add_hline(
        y=energy_threshold,
        line_dash='dash',
        line_color=COLORS['black'],
        line_width=2,
        annotation_text=f'Energy Threshold<br>{energy_threshold}',
        annotation_position='right',
        annotation_font_size=10
    )
    
    # Add semi-transparent prediction region
    fig.add_shape(
        type='rect',
        x0=tempo_threshold,
        y0=energy_threshold,
        x1=160,
        y1=100,
        fillcolor=COLORS['primary_green'],
        opacity=0.1,
        line=dict(width=0),
        name='Predicted Hit Region'
    )
    
    fig.update_layout(
        title='🎵 Train Your Model: Decision Boundaries',
        xaxis_title='Tempo (BPM)',
        yaxis_title='Energy Level',
        hovermode='closest',
        template='plotly_white',
        plot_bgcolor=COLORS['light_gray'],
        height=500,
        font=dict(size=12),
        legend=dict(x=0.02, y=0.98)
    )
    
    fig.update_xaxes(range=[60, 160], gridcolor='white', zeroline=False)
    fig.update_yaxes(range=[0, 100], gridcolor='white', zeroline=False)
    
    return fig


def create_accuracy_comparison_chart(
    training_accuracy: float,
    testing_accuracy: float
) -> go.Figure:
    """
    Create a bar chart comparing training vs. testing accuracy.
    
    Args:
        training_accuracy: Training accuracy (0-100)
        testing_accuracy: Testing accuracy (0-100)
    
    Returns:
        Plotly Figure object
    """
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=['Training', 'Testing'],
        y=[training_accuracy, testing_accuracy],
        marker=dict(
            color=[COLORS['primary_green'], COLORS['gold_accent']],
            line=dict(width=2, color='white')
        ),
        text=[f'{training_accuracy:.1f}%', f'{testing_accuracy:.1f}%'],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Accuracy: %{y:.1f}%<extra></extra>'
    ))
    
    fig.update_layout(
        title='📊 Model Performance Comparison',
        yaxis_title='Accuracy (%)',
        yaxis=dict(range=[0, 105]),
        template='plotly_white',
        plot_bgcolor=COLORS['light_gray'],
        height=400,
        font=dict(size=12),
        showlegend=False
    )
    
    return fig


def create_confusion_matrix_chart(
    confusion_matrix: Dict[str, int],
    title: str = 'Confusion Matrix'
) -> go.Figure:
    """
    Create a heatmap visualization of the confusion matrix.
    
    Args:
        confusion_matrix: Dictionary with keys 'TP', 'FP', 'FN', 'TN'
        title: Chart title
    
    Returns:
        Plotly Figure object
    """
    # Create 2x2 matrix
    matrix = [
        [confusion_matrix['TP'], confusion_matrix['FP']],
        [confusion_matrix['FN'], confusion_matrix['TN']]
    ]
    
    fig = go.Figure(data=go.Heatmap(
        z=matrix,
        x=['Predicted Hit', 'Predicted Non-Hit'],
        y=['Actually Hit', 'Actually Non-Hit'],
        text=[
            [f"TP: {confusion_matrix['TP']}", f"FP: {confusion_matrix['FP']}"],
            [f"FN: {confusion_matrix['FN']}", f"TN: {confusion_matrix['TN']}"]
        ],
        texttemplate='%{text}',
        textfont={"size": 12},
        colorscale=[
            [0, '#FFF8DC'],
            [1, COLORS['primary_green']]
        ],
        hovertemplate='%{text}<extra></extra>',
        showscale=False
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Predicted Label',
        yaxis_title='Actual Label',
        height=400,
        font=dict(size=12),
        template='plotly_white'
    )
    
    return fig


def create_ai_comparison_chart(
    student_train: float,
    student_test: float,
    ai_train: float,
    ai_test: float
) -> go.Figure:
    """
    Create a comparison chart for student model vs. AI model.
    
    Args:
        student_train: Student model training accuracy
        student_test: Student model testing accuracy
        ai_train: AI model training accuracy
        ai_test: AI model testing accuracy
    
    Returns:
        Plotly Figure object
    """
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Training Accuracy', 'Testing Accuracy')
    )
    
    fig.add_trace(
        go.Bar(x=['Your Model', 'AI Model'], y=[student_train, ai_train],
               name='Model Performance',
               marker_color=[COLORS['primary_green'], COLORS['gold_accent']],
               hovertemplate='<b>%{x}</b><br>%{y:.1f}%<extra></extra>'),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=['Your Model', 'AI Model'], y=[student_test, ai_test],
               name='Model Performance',
               marker_color=[COLORS['primary_green'], COLORS['gold_accent']],
               hovertemplate='<b>%{x}</b><br>%{y:.1f}%<extra></extra>',
               showlegend=False),
        row=1, col=2
    )
    
    fig.update_yaxes(range=[0, 105], title_text='Accuracy (%)', row=1, col=1)
    fig.update_yaxes(range=[0, 105], title_text='Accuracy (%)', row=1, col=2)
    
    fig.update_layout(
        title='🤖 AI vs. Human Challenge Results',
        height=400,
        font=dict(size=12),
        template='plotly_white',
        plot_bgcolor=COLORS['light_gray']
    )
    
    return fig

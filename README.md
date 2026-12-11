# 🎵 The Hit Song Challenge: Think Like a Data Scientist!

An interactive Streamlit web application for Cuesta College's High School STEM Day. This application introduces high school students (grades 9–12) to data science, machine learning, and predictive modeling through an engaging music-themed activity.

## 🎯 Overview

**The Hit Song Challenge** guides students through the complete data science workflow in 25–30 minutes without requiring prior programming or statistics experience. Students build a simple predictive model, test it on new data, and compare their results with an actual machine learning algorithm.

### Learning Objectives

By completing this activity, students will:

- ✓ Discover patterns hidden in data
- ✓ Build and test a prediction model  
- ✓ Explore how artificial intelligence learns from data
- ✓ Understand the difference between training and testing data
- ✓ Evaluate model performance using accuracy and confusion matrices
- ✓ Apply machine learning concepts to real-world scenarios

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip or uv package manager

### Local Installation

1. **Clone and enter the directory:**

   ```bash
   git clone https://github.com/profegabi40/STEMDay.git
   cd STEMDay
   ```

2. **Create a virtual environment:**

   ```bash
   # Using venv
   python -m venv venv
   source venv/bin/activate
   
   # OR using uv (faster)
   uv venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   # OR with uv
   uv sync
   ```

4. **Run the application:**

   ```bash
   streamlit run app.py
   ```

   Open `http://localhost:8501` in your browser

### Deploy to Streamlit Cloud

1. Push to GitHub
2. Go to [Streamlit Community Cloud](https://share.streamlit.io)
3. Click "New app" → Select this repository and `app.py`
4. Click Deploy

## 📋 Application Structure

### Seven Interactive Stages

1. **Welcome** - Introduction to the data science mission
2. **Explore the Data** - Interactive visualization and guided questions
3. **Train Your Model** - Build a classifier with adjustable thresholds
4. **Predict New Songs** - Apply the model to unseen testing data
5. **Evaluate Your Model** - Analyze performance and discuss generalization
6. **AI vs. Human Challenge** - Compare with a Decision Tree algorithm
7. **Discover Data Science** - Explore real-world applications

### Key Features

- 🎮 **Gamification** - Achievement badges and scoring (0–100 points)
- 📊 **Interactive Charts** - Plotly visualizations
- 🔒 **Session State** - Progress persists through navigation
- 🏫 **Instructor Mode** - Lesson plan and answer key
- 📱 **Mobile-Friendly** - Works on all devices
- ♿ **Accessible** - High contrast, keyboard navigation

## 📁 Project Structure

```
stem-day-data-science/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration & constants
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
├── .gitignore                  # Git rules
├── .streamlit/
│   └── config.toml            # Streamlit theme
├── data/
│   ├── training_songs.csv     # 12 training songs
│   └── testing_songs.csv      # 6 testing songs
├── utils/
│   ├── __init__.py
│   ├── model.py               # ML prediction functions
│   └── visualizations.py      # Plotly charts
└── tests/
    └── test_model.py          # Unit tests
```

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/ -v

# View test coverage
python -m pytest tests/ --cov=utils --cov-report=html
```

## 🎨 Customization

### Update College URLs

Edit `config.py`:

```python
URLS = {
    'cuesta_home': 'https://www.cuesta.edu',
    'data_science_program': 'https://www.cuesta.edu/programs/data-science',
    'admissions': 'https://www.cuesta.edu/admissions',
}
```

### Modify Datasets

Replace CSV files in `data/` directory (keep columns: Song, Tempo, Energy, Hit)

### Change Colors

Update `COLORS` in `config.py` and `.streamlit/config.toml`

## 🏆 Scoring System

| Component | Points | Criteria |
|-----------|------:|----------|
| Data Exploration | 15 | Complete all questions |
| Training Accuracy | 25 | Proportional (0–25) |
| Testing Accuracy | 50 | Proportional (0–50) |
| Reflection | 10 | Complete activity |
| **TOTAL** | **100** | |

## 🎯 Instructor Guide

### Suggested Timeline

- Introduction: 3 min
- Data Exploration: 5 min
- Model Training: 7 min
- Testing: 5 min
- Evaluation: 4 min
- AI Comparison: 3 min
- Career Connection: 3 min

**Enable Instructor Mode** in the sidebar for discussion questions and optimal model parameters.

## 📊 Datasets

### Training Data (12 songs)

Used to build the model. Students adjust tempo and energy thresholds to maximize accuracy.

### Testing Data (6 songs)

Unreleased songs for fair evaluation. Hit labels hidden until predictions submitted.

**Note:** Simulated datasets, not actual music industry data.

## 🛠️ Technical Stack

- Streamlit 1.32+
- Pandas 2.1+
- NumPy 1.26+
- Plotly 5.18+
- Scikit-learn 1.3+

## 🐛 Troubleshooting

**Module not found:**
```bash
pip install -r requirements.txt
```

**CSV files missing:**
```bash
ls data/training_songs.csv data/testing_songs.csv
```

**Streamlit cache issues:**
```bash
rm -rf ~/.streamlit/
streamlit run app.py
```

## 📱 Compatibility

- ✓ Desktop browsers (Chrome, Firefox, Safari, Edge)
- ✓ Tablets and mobile devices
- ✓ Screen readers for accessibility
- ✓ No audio requirements

## 📄 License

Educational use at Cuesta College

## 🙏 Acknowledgments

Developed for Cuesta College's Mathematics & Computer Science Division High School STEM Day

---

**Version:** 1.0.0

# Deployment Guide: The Hit Song Challenge

## Quick Start - Streamlit Community Cloud (Free)

### Prerequisites
- GitHub account (free)
- Streamlit account (free, linked to GitHub)

### Deployment Steps

1. **Sign in to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "Sign in with GitHub"
   - Authorize Streamlit to access your GitHub account

2. **Create a New App**
   - Click "New app" button
   - Select:
     - **Repository:** `profegabi40/STEMDay`
     - **Branch:** `main`
     - **Main file path:** `app.py`
   - Click "Deploy"

3. **Wait for Deployment**
   - Streamlit will build and deploy your app
   - This typically takes 1-2 minutes
   - You'll see a live URL once complete

4. **Test the App**
   - Open the provided URL in your browser
   - Test all 7 stages
   - Verify data loads correctly

### After Deployment

**Share with Students:**
- Send the live URL to teachers/students
- Works on desktop, tablet, and mobile
- No login required
- Each student gets an independent session

**Monitor Usage:**
- Streamlit Cloud free tier supports ~50 concurrent users
- For larger STEM Day events (100+ students), consider paid tier or self-hosting

---

## Alternative: Self-Hosting (Advanced)

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

# App opens at http://localhost:8501
```

### Docker Deployment
```bash
# Build Docker image
docker build -t hit-song-challenge .

# Run container
docker run -p 8501:8501 hit-song-challenge
```

### Production Deployment (AWS/Google Cloud)
- Use Streamlit's Cloud deployment guide
- Or containerize with Docker and deploy to cloud provider
- Requires some DevOps knowledge

---

## Customization Before Deployment

### Edit Branding
Edit `config.py`:
```python
# Update these URLs with actual Cuesta College links
URLS = {
    'data_science_program': 'https://www.cuesta.edu/...',
    'math_cs_division': 'https://www.cuesta.edu/...',
    'admissions': 'https://www.cuesta.edu/...',
    'program_qr': 'https://...'  # QR code image URL
}

# Optional: Update colors to your brand
COLORS = {
    'primary_green': '#008445',
    'black': '#000000',
    'white': '#FFFFFF',
    'light_gray': '#F4F6F5',
    'gold_accent': '#FFC857',
    ...
}
```

### Add Cuesta College Logo
1. Add logo image to `assets/` folder
2. Update `app.py` line ~110:
```python
st.image('assets/cuesta_logo.png', width=150)
```

### Customize Datasets
Replace `data/training_songs.csv` and `data/testing_songs.csv` with your own data:
- Keep same columns: Song, Tempo, Energy, Hit
- Hit = 1 (popular song), 0 (not popular)

---

## Troubleshooting

### App Won't Deploy
- Check all files are committed to GitHub (`git status`)
- Ensure `requirements.txt` is in root directory
- Verify `app.py` exists and is the main file
- Check GitHub repository visibility (should be public)

### "ModuleNotFoundError" After Deployment
- Ensure all packages are listed in `requirements.txt`
- Verify no local imports that won't exist in cloud
- Check Python version compatibility (3.11+)

### App Runs Slowly
- Streamlit Community Cloud free tier has limited CPU
- Optimize by:
  - Reducing dataset size
  - Using `@st.cache_data` for expensive operations (already done)
  - Simplifying visualizations

### Students See Different Data
- This is expected! Each session has independent state
- Users must refresh page to clear their session
- Testing data revealed only after prediction submission

---

## Performance Expectations

### Streamlit Community Cloud (Free Tier)
- **Max Concurrent Users:** ~50
- **RAM:** 1 GB
- **CPU:** 1 vCPU
- **Storage:** 1 GB
- **Cold Start Time:** 10-30 seconds
- **Cost:** Free

### Recommended Setup
- For small STEM Day (< 50 students): Free tier is fine
- For large event (> 50 students): 
  - Upgrade to Streamlit Community Cloud paid tier (~$5/month)
  - Or self-host on AWS/Google Cloud
  - Or deploy multiple instances

---

## Instructor Access

### Instructor Mode (In-App)
- Toggle "Instructor Mode" in sidebar
- Access lesson plan, discussion questions, optimal thresholds
- View expected results for different threshold combinations
- No password - for presentation convenience only

### Resetting for Next Class
1. Instructor clicks sidebar toggle for Instructor Mode
2. Follow instructions to reset activity
3. All student progress cleared
4. Ready for next group

---

## Support & Resources

**Streamlit Docs:**
- [Streamlit Documentation](https://docs.streamlit.io)
- [Deployment Guide](https://docs.streamlit.io/deploy)

**Project Files:**
- `app.py` - Main application (1,000+ lines)
- `config.py` - Configuration and constants
- `utils/model.py` - ML functions (tested)
- `utils/visualizations.py` - Plotly charts
- `data/training_songs.csv` - Training dataset (12 songs)
- `data/testing_songs.csv` - Testing dataset (6 songs)
- `tests/test_model.py` - 27 unit tests

**Questions?**
- Check README.md for general information
- Review inline code comments for implementation details
- Run tests: `python -m unittest tests.test_model -v`

---

## Deployment Checklist

Before going live:
- [ ] All files committed and pushed to GitHub
- [ ] Repository is public
- [ ] `requirements.txt` is in root directory
- [ ] `app.py` exists and runs locally
- [ ] All 27 unit tests pass locally
- [ ] Datasets load correctly
- [ ] All 7 stages work
- [ ] Mobile layout looks good
- [ ] Cuesta College branding/URLs customized (optional)
- [ ] Instructor mode tested

---

**Status:** ✅ **Ready for Production**

The Hit Song Challenge is fully tested and ready for Cuesta College's STEM Day event!

Deployment time: < 2 minutes  
Expected user experience: Seamless, no login required, 25-30 minute activity

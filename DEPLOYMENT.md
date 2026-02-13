 # Deploy to Streamlit Cloud (5 Minutes)

## 🚀 Step-by-Step Deployment

### Step 1: Push Code to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - AI Summarizer"

# Create repo on GitHub (go to github.com/new)
# Then connect and push:
git remote add origin https://github.com/YOUR_USERNAME/summarizer-agent.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. **Go to**: https://share.streamlit.io

2. **Sign in** with GitHub

3. **Click** "New app" button

4. **Fill in**:
   - Repository: `YOUR_USERNAME/summarizer-agent`
   - Branch: `main`
   - Main file path: `streamlit_app.py`

5. **Click** "Advanced settings"

6. **Add secrets** (paste this):
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key_here"
   AGENTOPS_API_KEY = "2dd606e1-32a3-46b1-920f-4ac3bc246c87"
   ```

7. **Click** "Deploy"

8. **Wait** 2-3 minutes for deployment

### Step 3: Access Your App

Your app will be live at:
```
https://YOUR_USERNAME-summarizer-agent-streamlit-app-xxxxx.streamlit.app
```

## ✅ That's It!

- **Free hosting** ✓
- **Automatic HTTPS** ✓
- **Auto-updates** on git push ✓
- **Share URL** with anyone ✓

## 🔄 To Update Your App

```bash
# Make changes to your code
git add .
git commit -m "Update feature"
git push

# Streamlit Cloud auto-deploys in ~1 minute
```

## 💡 Tips

- Keep `.env` file in `.gitignore` (don't push API keys!)
- Use Streamlit Cloud secrets for API keys
- Free tier: Unlimited public apps
- App sleeps after inactivity (wakes on visit)

## 🆘 Troubleshooting

**App won't start?**
- Check secrets are added correctly
- Verify `requirements.txt` has all packages
- Check logs in Streamlit Cloud dashboard

**Need to update secrets?**
- Go to app settings → Secrets
- Edit and save
- App will restart automatically
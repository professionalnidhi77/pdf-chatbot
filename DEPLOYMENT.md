# Deployment Guide for RAG PDF Chatbot

## Step 1: Create GitHub Repository
1. Go to https://github.com and sign in
2. Click "New repository"
3. Name it something like "rag-pdf-chatbot" or "pdf-chatbot"
4. Make it public or private (your choice)
5. Don't initialize with README (we already have one)
6. Click "Create repository"

## Step 2: Push Your Code to GitHub
After creating the repository, GitHub will show you commands. Run these in your terminal:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

## Step 3: Deploy to Streamlit Cloud
1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository from the dropdown
5. Set the main file path to: `aap.py`
6. Click "Deploy!"

## Step 4: Add Environment Variables
In Streamlit Cloud:
1. Go to your app settings
2. Add your Google AI API key as a secret:
   - Name: `GOOGLE_API_KEY`
   - Value: Your actual API key

## Your App URL
Once deployed, you'll get a URL like: `https://your-app-name.streamlit.app`

## Alternative Deployment Options
If you prefer other platforms:
- **Heroku**: More complex setup required
- **Railway**: Similar to Streamlit Cloud
- **Vercel**: Not ideal for Streamlit apps
- **AWS/GCP/Azure**: More advanced deployment

Streamlit Cloud is the easiest option for Streamlit apps!
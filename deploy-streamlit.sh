#!/bin/bash
# deploy-streamlit.sh - Automated deployment script

echo "========================================"
echo "Streamlit Cloud Deployment Helper"
echo "========================================"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
    echo "✅ Git initialized"
fi

# Check if remote exists
if ! git remote | grep -q "origin"; then
    echo ""
    echo "Enter your GitHub repository URL:"
    read repo_url
    git remote add origin $repo_url
    echo "✅ Remote added"
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo ""
    echo "Uncommitted changes detected."
    echo "Enter commit message:"
    read commit_msg
    
    git add .
    git commit -m "$commit_msg"
    echo "✅ Changes committed"
fi

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✅ Successfully pushed to GitHub"
    echo ""
    echo "========================================"
    echo "Next Steps:"
    echo "========================================"
    echo "1. Go to https://share.streamlit.io"
    echo "2. Click 'New app'"
    echo "3. Select your repository"
    echo "4. Set main file to: app.py"
    echo "5. Click 'Deploy'"
    echo ""
    echo "Your app will be available at:"
    echo "https://YOUR_USERNAME-YOUR_REPO.streamlit.app"
    echo "========================================"
else
    echo "❌ Push failed. Please check your credentials."
fi
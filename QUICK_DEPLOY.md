# Quick Deploy Guide (5 Minutes)

## 🚀 Fast Track Deployment

### Part 1: GitHub (2 minutes)

```bash
# 1. Create repo on GitHub.com
#    Name: personal-finance-manager
#    Visibility: Public

# 2. Run these commands in your project folder:
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/personal-finance-manager.git
git branch -M main
git push -u origin main
```

**Replace YOUR_USERNAME with your GitHub username!**

---

### Part 2: Render (3 minutes)

1. **Go to:** https://render.com
2. **Sign up** with GitHub account
3. **Click:** "New +" → "Web Service"
4. **Select:** your repository (personal-finance-manager)
5. **Click:** "Connect"
6. **Verify settings:**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Instance Type: Free
7. **Click:** "Create Web Service"
8. **Wait:** 2-3 minutes for deployment
9. **Done!** Click your app URL

---

## 🎯 Your App URLs

**GitHub:** `https://github.com/YOUR_USERNAME/personal-finance-manager`

**Live App:** `https://personal-finance-manager-xxxx.onrender.com`

---

## 🔄 To Update Later

```bash
# Make changes to your code, then:
git add .
git commit -m "Updated XYZ"
git push origin main

# Render auto-deploys in 2-3 minutes!
```

---

## ⚠️ Important

- **First load:** Takes 30-60 seconds (free tier wakes up)
- **Data:** Resets on each deploy (free tier limitation)
- **Perfect for:** Student projects & portfolios

---

## ✅ Done!

Your app is now live on the internet! 🎉

For detailed instructions, see: `DEPLOYMENT_STEPS.md`

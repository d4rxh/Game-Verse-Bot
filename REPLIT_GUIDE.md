# 🚀 GameVerse on Replit - Quick Start Guide

## Step-by-Step Setup (5 minutes)

### Step 1: Get Your Bot Token ⚙️

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send the message: `/newbot`
3. Choose a name (e.g., "GameVerse Bot")
4. Choose a username (e.g., "gameverse_bot")
5. Copy your **Bot Token** (looks like: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)

---

### Step 2: Create Replit Project 📝

1. Go to [Replit.com](https://replit.com)
2. Click **"Create"** button
3. Choose one of these options:

**Option A: Import from GitHub (Recommended)**
- Click "Import from GitHub"
- Paste: `https://github.com/yourusername/gameverse.git`
- Click Import

**Option B: Upload Files Manually**
- Click "Create" → Select "Python"
- Upload all files from the project

---

### Step 3: Add Bot Token 🔐

1. In Replit, click the **lock icon** on the left sidebar (Secrets)
2. Click **"Add new secret"**
3. Fill in:
   - **Key:** `TELEGRAM_BOT_TOKEN`
   - **Value:** (Paste your bot token from step 1)
4. Click **"Add Secret"**

---

### Step 4: Install Dependencies 📦

In the Replit console (bottom), run:

```bash
pip install -r requirements.txt
```

Wait for it to complete (should show "✓ Installed")

---

### Step 5: Run the Bot 🎮

Click the **"Run"** button at the top (or in console type):

```bash
python gameverse_bot.py
```

You should see:
```
INFO:telegram.ext._application:Application initialized.
INFO:telegram.ext._application:Application started polling.
```

**✅ Bot is now running!**

---

### Step 6: Test Your Bot 🧪

1. Go to Telegram
2. Search for your bot username (e.g., @gameverse_bot)
3. Click **"Start"** or send `/start`
4. You should see the welcome image with all games!
5. Try a game: `/tictactoe` or `/rps`

---

## 🎮 Using Your Bot

### In Private Chat:
- Send `/start` → See all features
- Send `/quiz` → Start a quiz game
- Send `/leaderboard` → See rankings

### In Group Chat:
1. Add your bot to a Telegram group
2. Give it admin permissions
3. Users can play games with `/tictactoe`, `/quiz`, etc.
4. All scores are tracked globally!

---

## 🔄 Keep Bot Running 24/7 (Optional)

### Option 1: Replit Pro (Easiest) ⭐
- Upgrade to Replit Pro ($7/month)
- Click "Always On" toggle
- Bot runs forever!

### Option 2: UptimeRobot (Free)
1. Go to [UptimeRobot.com](https://uptimerobot.com)
2. Create account (free)
3. Add new monitor:
   - Type: **HTTP(s)**
   - URL: Your Replit URL (found in top-right)
   - Check every 5 minutes
4. Done! Bot stays online

### Option 3: GitHub Actions (Advanced)
- Use GitHub Actions to redeploy automatically
- See GitHub documentation for setup

---

## 🐛 Common Issues & Fixes

### Bot doesn't respond to /start

**Fix:** 
1. Make sure you're chatting with the right bot name
2. Check that the bot token is correctly added to secrets
3. Restart the bot (click Run again)

### "Module not found" error

**Fix:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Database errors

**Fix:**
```bash
# In console, delete the old database:
rm gameverse_db.json
```
Then restart the bot.

### Replit keeps stopping

**Reason:** Free Replit projects have 1-hour inactivity limit

**Solution:** Use UptimeRobot (Step 7 above) to ping it every 5 minutes

---

## 📊 Monitoring Your Bot

### View Logs:
In Replit console, you'll see real-time logs:
```
INFO:telegram.ext._application:User 123456 started game: quiz
INFO:telegram.ext._application:User 123456 earned 15 points
```

### Check Database:
Your scores are saved in `gameverse_db.json`
- You can view it in Replit file explorer
- Contains all user stats and leaderboard data

---

## 🎯 Next Steps

1. **Customize Colors**: Edit `create_welcome_image()` in `gameverse_bot.py`
2. **Add More Games**: Create game classes in `games.py`
3. **Modify Points**: Edit points in `config.py`
4. **Deploy on GitHub**: Upload to GitHub for backup & sharing

---

## ✨ Tips & Tricks

### Add to More Groups:
- Search for your bot in Telegram
- Add it to different groups
- Each group shares the same leaderboard!

### Promote Your Bot:
- Share your bot link: `https://t.me/your_bot_username`
- Add to group chats
- Watch users compete for points! 🏆

### Customize Welcome:
Edit in `gameverse_bot.py` → `create_welcome_image()`:
```python
draw.text((400, 30), "YOUR BOT NAME", ...)
```

---

## 📞 Support

- **GitHub Issues**: Report bugs
- **Telegram**: Test features in groups
- **Questions**: Check README.md for full documentation

---

## 🎉 Congratulations!

Your bot is now live! 🚀

**Start playing and earn points!** 🏆

Happy gaming! 🎮

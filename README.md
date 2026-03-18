# 🎮 GameVerse - Ultimate Telegram Game Bot

Transform your Telegram group chats into an **interactive gaming zone** with GameVerse! 🚀

An all-in-one game bot featuring 7+ different games, real-time leaderboards, and a comprehensive points system.

![Telegram](https://img.shields.io/badge/Telegram-Bot-blue?style=flat-square&logo=telegram)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-red?style=flat-square)

---

## 🎯 Features

### 🎮 7 Exciting Games

- **⭕ Tic Tac Toe** - Classic 3x3 board game against AI
- **✊ Rock Paper Scissors** - Quick reaction game with instant results
- **🌍 Country Guess** - Two modes: Emoji identification & Map descriptions
- **❓ Quiz & Trivia** - Test your general knowledge
- **😂 Emoji Movie Game** - Guess movies from emoji combinations
- **✍️ LingoGrid** - Word puzzle with grid challenges
- **🧠 Riddles** - Brain teasers and classic riddles

### 🏆 Game System Features

- **⭐ Points System** - Earn points for correct answers
- **📊 Leaderboard** - Global rankings with top 10 players
- **👤 User Profiles** - Track your stats and progress
- **📱 Multiplayer Support** - Play with friends in groups
- **💾 Persistent Storage** - All data saved automatically
- **🎨 Beautiful UI** - Interactive buttons and intuitive interface

---

## 📋 Requirements

- Python 3.8 or higher
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- `pip` package manager

---

## 🚀 Quick Start

### 1. **Get Your Bot Token**

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy your Bot Token

### 2. **Clone/Download the Repository**

```bash
git clone https://github.com/yourusername/gameverse.git
cd gameverse
```

### 3. **Install Dependencies**

```bash
pip install -r requirements.txt
```

### 4. **Set Up Environment Variables**

**Option A: Using `.env` file (Recommended for local testing)**

Create a `.env` file in the project root:

```bash
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

**Option B: Set as System Environment Variable**

```bash
# Linux/Mac
export TELEGRAM_BOT_TOKEN="your_bot_token_here"

# Windows (Command Prompt)
set TELEGRAM_BOT_TOKEN=your_bot_token_here

# Windows (PowerShell)
$env:TELEGRAM_BOT_TOKEN="your_bot_token_here"
```

### 5. **Run the Bot**

```bash
python gameverse_bot.py
```

You should see:
```
INFO:telegram.ext._application:Application initialized.
INFO:telegram.ext._application:Application started polling.
```

---

## 🚀 Deploy on Replit

### Step-by-Step Guide

1. **Go to [Replit.com](https://replit.com)** and sign up/login

2. **Create a New Repl:**
   - Click "Create" → "Import from GitHub"
   - Paste your GitHub repo URL
   - OR click "Create" → "Python" and upload files manually

3. **Set Up Environment Variable:**
   - Click the lock icon (Secrets) on the left sidebar
   - Add a new secret:
     - Key: `TELEGRAM_BOT_TOKEN`
     - Value: Your bot token from @BotFather

4. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Bot:**
   - Click the "Run" button
   - Or type in console: `python gameverse_bot.py`

6. **Keep Bot Running 24/7 (Optional):**
   - Use a service like [UptimeRobot](https://uptimerobot.com) to ping your Replit app
   - Or use Replit's Always On feature (Replit Pro)

---

## 📂 Project Structure

```
gameverse/
├── gameverse_bot.py       # Main bot application
├── games.py               # All game logic and mechanics
├── database.py            # User data & leaderboard management
├── gameverse_db.json      # Database file (auto-created)
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .env                  # Environment variables (create this)
```

---

## 📖 Commands Reference

### 🎮 Game Commands

| Command | Description |
|---------|-------------|
| `/tictactoe` | Play Tic Tac Toe against AI |
| `/rps` | Rock Paper Scissors game |
| `/country` | Country guessing challenge |
| `/quiz` | Test your knowledge |
| `/emoji` | Guess movies from emojis |
| `/lingogrid` | Word puzzle game |
| `/riddle` | Solve brain teasers |

### 📊 Utility Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message with all features & commands |
| `/games` | View all available games |
| `/leaderboard` | See top 10 players |
| `/profile` | View your personal stats |
| `/help` | Get help and command list |

---

## 🎮 Game Details & Points

### Points System

- **Rock Paper Scissors**: 20 points for win, 10 for draw
- **Quiz**: 15 points per correct answer
- **Emoji Movie**: 25 points
- **LingoGrid**: 30 points
- **Riddles**: 50 points
- **Country Guess**: 20 points
- **Tic Tac Toe**: 25 points for win

### Example Gameplay

```
User: /quiz
Bot: ❓ Quiz Game
     Question 1: What is the capital of France?
     [Paris] [London] [Berlin] [Madrid]

User: (clicks Paris)
Bot: ✅ Correct! 🎉
     +15 points!
```

---

## 💾 Data Storage

The bot uses a simple JSON-based database (`gameverse_db.json`) to store:

- User profiles (username, points, games played)
- Game statistics
- Leaderboard rankings
- Join dates and last game timestamp

**File Structure:**
```json
{
  "users": {
    "123456789": {
      "username": "john_doe",
      "points": 150,
      "games_played": 10,
      "games_won": 7,
      "joined_date": "2024-01-15",
      "last_game": "2024-01-15 14:30:00"
    }
  }
}
```

---

## 🔧 Customization

### Add More Games

Edit `games.py` and add your game class:

```python
class NewGame:
    def __init__(self):
        # Initialize game
        pass
    
    def get_question(self):
        # Return game content
        pass
```

Then add a handler in `gameverse_bot.py`:

```python
async def newgame_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
    game = NewGame()
    # Game logic here
```

### Modify Points

Edit point values in `gameverse_bot.py` in the `button_callback` and `message_handler` methods:

```python
db.add_points(user_id, 100)  # Change 100 to desired points
```

### Change Welcome Image

Edit the `create_welcome_image()` method in `gameverse_bot.py` to customize:
- Colors (hex codes like `#00d4ff`)
- Text size and content
- Layout and positioning

---

## 🐛 Troubleshooting

### Bot doesn't respond

**Check 1:** Verify token is correct
```bash
curl https://api.telegram.org/botYOUR_TOKEN/getMe
```

**Check 2:** Ensure bot is in the group and has permissions

**Check 3:** Check console logs for errors

### Dependencies not installing

```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Database errors

Delete `gameverse_db.json` and restart (it will be recreated):

```bash
rm gameverse_db.json
python gameverse_bot.py
```

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## ✨ Credits

Created with ❤️ for the Telegram community

- Bot Framework: [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- Image Generation: [Pillow](https://python-pillow.org/)

---

## 📧 Support

- Issues & Bug Reports: [GitHub Issues](https://github.com/yourusername/gameverse/issues)
- Suggestions: Open a discussion or issue
- Contact: [@yourusername](https://t.me/yourusername)

---

## 🚀 Future Updates

- [ ] Daily challenges
- [ ] Group tournaments
- [ ] More games (Hangman, Word Scramble, etc.)
- [ ] Achievement badges
- [ ] Seasonal leaderboards
- [ ] Team competitions
- [ ] Custom game creation

---

## 📊 Stats

```
Total Games: 7+
Total Commands: 13
Data Storage: JSON (Lightweight & Replit compatible)
Response Time: < 1 second
Max Players: Unlimited
```

---

**Made with 💜 for gamers**

⭐ If you like this project, please give it a star on GitHub!

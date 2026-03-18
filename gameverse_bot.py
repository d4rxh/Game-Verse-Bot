import logging
import json
import os
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ChatMember
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from telegram.constants import ParseMode
from PIL import Image, ImageDraw, ImageFont
import io
from games import TicTacToe, RockPaperScissors, CountryGuess, Quiz, EmojiGame, LingoGrid, Riddles
from database import Database

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Initialize database
db = Database()

class GameVerseBot:
    def __init__(self, token):
        self.token = token
        self.app = Application.builder().token(token).build()
        self.setup_handlers()
        
    def setup_handlers(self):
        """Setup all command and callback handlers"""
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("leaderboard", self.leaderboard_command))
        self.app.add_handler(CommandHandler("profile", self.profile_command))
        self.app.add_handler(CommandHandler("games", self.games_command))
        
        # Game handlers
        self.app.add_handler(CommandHandler("tictactoe", self.tictactoe_command))
        self.app.add_handler(CommandHandler("rps", self.rps_command))
        self.app.add_handler(CommandHandler("country", self.country_command))
        self.app.add_handler(CommandHandler("quiz", self.quiz_command))
        self.app.add_handler(CommandHandler("emoji", self.emoji_command))
        self.app.add_handler(CommandHandler("lingogrid", self.lingogrid_command))
        self.app.add_handler(CommandHandler("riddle", self.riddle_command))
        
        # Callback handlers
        self.app.add_handler(CallbackQueryHandler(self.button_callback))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.message_handler))
        
    async def create_welcome_image(self):
        """Create a beautiful welcome image with all games and commands"""
        img = Image.new('RGB', (800, 1000), color='#1a1a2e')
        draw = ImageDraw.Draw(img)
        
        try:
            title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
            section_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
            text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
        except:
            title_font = ImageFont.load_default()
            section_font = ImageFont.load_default()
            text_font = ImageFont.load_default()
        
        # Title
        draw.text((400, 30), "🎮 GAMEVERSE 🎮", font=title_font, fill='#00d4ff', anchor="mm")
        draw.text((400, 80), "Ultimate Game Bot for Telegram Groups", font=section_font, fill='#00ff88', anchor="mm")
        
        y_pos = 130
        
        # Games Section
        draw.text((50, y_pos), "⭕ TIC TAC TOE", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/tictactoe - Play classic TicTacToe", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "✊ ROCK PAPER SCISSORS", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/rps - Quick game with AI", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "🌍 COUNTRY GUESS", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/country - Guess countries (2 modes)", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "❓ QUIZ GAME", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/quiz - General knowledge questions", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "😂 EMOJI GAME", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/emoji - Guess the movie from emojis", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "✍️ LINGOGRID", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/lingogrid - Word puzzle challenge", font=text_font, fill='#ffffff')
        
        y_pos += 45
        draw.text((50, y_pos), "🧠 RIDDLES", font=section_font, fill='#ff006e')
        y_pos += 35
        draw.text((60, y_pos), "/riddle - Brain teasers and riddles", font=text_font, fill='#ffffff')
        
        y_pos += 50
        draw.text((50, y_pos), "📊 OTHER COMMANDS", font=section_font, fill='#00ff88')
        y_pos += 35
        draw.text((60, y_pos), "/leaderboard - Global rankings", font=text_font, fill='#ffffff')
        y_pos += 25
        draw.text((60, y_pos), "/profile - Your stats & points", font=text_font, fill='#ffffff')
        y_pos += 25
        draw.text((60, y_pos), "/games - All available games", font=text_font, fill='#ffffff')
        y_pos += 25
        draw.text((60, y_pos), "/help - Get help", font=text_font, fill='#ffffff')
        
        y_pos += 40
        draw.text((400, y_pos), "🏆 Earn Points • Climb Leaderboards 🏆", 
                 font=section_font, fill='#ffd60a', anchor="mm")
        
        # Convert to bytes
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        return img_byte_arr
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command with welcome image"""
        user_id = update.effective_user.id
        username = update.effective_user.username or update.effective_user.first_name
        
        # Register user
        db.add_user(user_id, username)
        
        # Create welcome image
        welcome_image = await self.create_welcome_image()
        
        welcome_text = (
            f"🎮 Welcome to <b>GAMEVERSE</b>, {username}!\n\n"
            f"Transform your group chats into an <b>interactive gaming zone</b>! 🚀\n\n"
            f"<b>Features:</b>\n"
            f"✨ 7 Different Games\n"
            f"🏆 Points & Leaderboards\n"
            f"👥 Multiplayer Support\n"
            f"💾 Statistics Tracking\n\n"
            f"Use /games to see all games or /help for commands!"
        )
        
        await update.message.reply_photo(
            photo=welcome_image,
            caption=welcome_text,
            parse_mode=ParseMode.HTML
        )
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = (
            "<b>🎮 GAMEVERSE HELP</b>\n\n"
            "<b>🎯 GAMES:</b>\n"
            "⭕ /tictactoe - Play TicTacToe\n"
            "✊ /rps - Rock Paper Scissors\n"
            "🌍 /country - Country Guessing Game\n"
            "❓ /quiz - Quiz & Trivia\n"
            "😂 /emoji - Movie from Emojis\n"
            "✍️ /lingogrid - Word Puzzle\n"
            "🧠 /riddle - Brain Teaser Riddles\n\n"
            "<b>📊 STATS & RANKING:</b>\n"
            "/leaderboard - View top players\n"
            "/profile - Your personal stats\n"
            "/games - List all games\n\n"
            "<b>💡 How to Play:</b>\n"
            "1. Use /start to see all features\n"
            "2. Pick a game and follow the instructions\n"
            "3. Earn points for correct answers\n"
            "4. Climb the leaderboard! 🏆"
        )
        
        await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)
    
    async def games_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show all available games"""
        keyboard = [
            [InlineKeyboardButton("⭕ Tic Tac Toe", callback_data="game_tictactoe")],
            [InlineKeyboardButton("✊ Rock Paper Scissors", callback_data="game_rps")],
            [InlineKeyboardButton("🌍 Country Guess", callback_data="game_country")],
            [InlineKeyboardButton("❓ Quiz Game", callback_data="game_quiz")],
            [InlineKeyboardButton("😂 Emoji Game", callback_data="game_emoji")],
            [InlineKeyboardButton("✍️ LingoGrid", callback_data="game_lingogrid")],
            [InlineKeyboardButton("🧠 Riddles", callback_data="game_riddle")],
        ]
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            "🎮 <b>Choose a Game:</b>",
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )
    
    async def leaderboard_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show leaderboard"""
        leaderboard = db.get_leaderboard(limit=10)
        
        if not leaderboard:
            await update.message.reply_text("📊 <b>Leaderboard</b>\n\nNo players yet!", parse_mode=ParseMode.HTML)
            return
        
        text = "🏆 <b>TOP PLAYERS</b> 🏆\n\n"
        for idx, (user_id, username, points) in enumerate(leaderboard, 1):
            medal = "🥇" if idx == 1 else "🥈" if idx == 2 else "🥉" if idx == 3 else f"#{idx}"
            text += f"{medal} <b>{username}</b> - {points} points\n"
        
        await update.message.reply_text(text, parse_mode=ParseMode.HTML)
    
    async def profile_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show user profile"""
        user_id = update.effective_user.id
        user_data = db.get_user_stats(user_id)
        
        if not user_data:
            await update.message.reply_text("❌ No profile found. Use /start first!")
            return
        
        text = (
            f"👤 <b>Profile - {user_data['username']}</b>\n\n"
            f"⭐ Points: <b>{user_data['points']}</b>\n"
            f"🎮 Games Played: <b>{user_data['games_played']}</b>\n"
            f"✅ Games Won: <b>{user_data['games_won']}</b>\n"
            f"📅 Joined: <b>{user_data['joined_date']}</b>"
        )
        
        await update.message.reply_text(text, parse_mode=ParseMode.HTML)
    
    async def tictactoe_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start TicTacToe game"""
        game = TicTacToe()
        keyboard = game.get_keyboard()
        
        await update.message.reply_text(
            "⭕ <b>Tic Tac Toe</b> - Play Against AI\n\n" + game.board_to_string(),
            reply_markup=keyboard,
            parse_mode=ParseMode.HTML
        )
        context.user_data['game'] = game
        context.user_data['game_type'] = 'tictactoe'
    
    async def rps_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start Rock Paper Scissors"""
        keyboard = [
            [InlineKeyboardButton("✊ Rock", callback_data="rps_rock"),
             InlineKeyboardButton("✋ Paper", callback_data="rps_paper"),
             InlineKeyboardButton("✌️ Scissors", callback_data="rps_scissors")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            "✊ <b>Rock Paper Scissors</b>\n\nChoose your move:",
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )
        context.user_data['game_type'] = 'rps'
    
    async def country_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start Country Guess game"""
        keyboard = [
            [InlineKeyboardButton("🌍 Emoji Mode", callback_data="country_emoji")],
            [InlineKeyboardButton("🗺️ Map Mode", callback_data="country_map")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            "🌍 <b>Country Guess Game</b>\n\nChoose a mode:",
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )
    
    async def quiz_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start Quiz game"""
        game = Quiz()
        question = game.get_next_question()
        keyboard = game.get_keyboard()
        
        await update.message.reply_text(
            f"❓ <b>Quiz Game</b>\n\n<b>Question 1:</b>\n{question}",
            reply_markup=keyboard,
            parse_mode=ParseMode.HTML
        )
        context.user_data['game'] = game
        context.user_data['game_type'] = 'quiz'
        context.user_data['quiz_score'] = 0
    
    async def emoji_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start Emoji Game"""
        game = EmojiGame()
        emoji_hint, movie = game.get_next_movie()
        
        await update.message.reply_text(
            f"😂 <b>Emoji Movie Game</b>\n\nGuess the movie:\n\n<b>{emoji_hint}</b>\n\nReply with the movie name:",
            parse_mode=ParseMode.HTML
        )
        context.user_data['game'] = game
        context.user_data['game_type'] = 'emoji'
        context.user_data['emoji_answer'] = movie
    
    async def lingogrid_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start LingoGrid game"""
        game = LingoGrid()
        grid, word = game.get_puzzle()
        
        await update.message.reply_text(
            f"✍️ <b>LingoGrid - Word Puzzle</b>\n\nFind hidden words in the grid:\n\n<code>{grid}</code>\n\n"
            f"Clue: {word['clue']}\nWord length: {len(word['word'])} letters\n\nReply with the word:",
            parse_mode=ParseMode.HTML
        )
        context.user_data['game'] = game
        context.user_data['game_type'] = 'lingogrid'
        context.user_data['lingogrid_answer'] = word['word'].lower()
    
    async def riddle_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start Riddles game"""
        game = Riddles()
        riddle, answer = game.get_riddle()
        
        await update.message.reply_text(
            f"🧠 <b>Riddle Challenge</b>\n\n{riddle}\n\nReply with your answer:",
            parse_mode=ParseMode.HTML
        )
        context.user_data['game'] = game
        context.user_data['game_type'] = 'riddles'
        context.user_data['riddle_answer'] = answer.lower()
    
    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle all button clicks"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        user_id = update.effective_user.id
        
        if data.startswith('game_'):
            # Redirect to game commands
            game_type = data.replace('game_', '')
            if game_type == 'tictactoe':
                await self.tictactoe_command(update, context)
            elif game_type == 'rps':
                await self.rps_command(update, context)
            elif game_type == 'country':
                await self.country_command(update, context)
            elif game_type == 'quiz':
                await self.quiz_command(update, context)
            elif game_type == 'emoji':
                await self.emoji_command(update, context)
            elif game_type == 'lingogrid':
                await self.lingogrid_command(update, context)
            elif game_type == 'riddle':
                await self.riddle_command(update, context)
        
        elif data.startswith('rps_'):
            # Rock Paper Scissors logic
            choice = data.replace('rps_', '')
            rps = RockPaperScissors()
            result, ai_choice, points = rps.play(choice)
            
            await query.edit_message_text(
                text=f"✊ <b>Rock Paper Scissors</b>\n\n"
                     f"Your choice: <b>{choice}</b>\n"
                     f"AI choice: <b>{ai_choice}</b>\n\n"
                     f"Result: <b>{result}</b>\n"
                     f"Points earned: <b>{points}</b>",
                parse_mode=ParseMode.HTML
            )
            
            if points > 0:
                db.add_points(user_id, points)
    
    async def message_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle text messages for game responses"""
        user_id = update.effective_user.id
        game_type = context.user_data.get('game_type')
        message_text = update.message.text.strip().lower()
        
        if game_type == 'emoji':
            answer = context.user_data.get('emoji_answer', '').lower()
            if answer in message_text:
                db.add_points(user_id, 25)
                await update.message.reply_text(
                    f"✅ <b>Correct!</b> 🎉\nThe movie was: <b>{context.user_data['emoji_answer']}</b>\n"
                    f"+25 points!",
                    parse_mode=ParseMode.HTML
                )
            else:
                await update.message.reply_text(
                    f"❌ Wrong! The answer was: <b>{context.user_data['emoji_answer']}</b>",
                    parse_mode=ParseMode.HTML
                )
            context.user_data['game_type'] = None
        
        elif game_type == 'lingogrid':
            answer = context.user_data.get('lingogrid_answer', '')
            if message_text == answer:
                db.add_points(user_id, 30)
                await update.message.reply_text(
                    f"✅ <b>Correct!</b> 🎉\nThe word was: <b>{answer}</b>\n"
                    f"+30 points!",
                    parse_mode=ParseMode.HTML
                )
            else:
                await update.message.reply_text(
                    f"❌ Wrong! The answer was: <b>{answer}</b>",
                    parse_mode=ParseMode.HTML
                )
            context.user_data['game_type'] = None
        
        elif game_type == 'riddles':
            answer = context.user_data.get('riddle_answer', '')
            if answer in message_text:
                db.add_points(user_id, 50)
                await update.message.reply_text(
                    f"✅ <b>Correct!</b> 🎉\n"
                    f"+50 points!",
                    parse_mode=ParseMode.HTML
                )
            else:
                await update.message.reply_text(
                    f"❌ Wrong! The answer was: <b>{answer}</b>",
                    parse_mode=ParseMode.HTML
                )
            context.user_data['game_type'] = None
    
    def run(self):
        """Start the bot"""
        self.app.run_polling()

# Main execution
if __name__ == '__main__':
    TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    if not TOKEN:
        raise ValueError("Please set TELEGRAM_BOT_TOKEN environment variable")
    
    bot = GameVerseBot(TOKEN)
    bot.run()

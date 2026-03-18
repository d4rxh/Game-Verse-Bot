# GameVerse Bot Configuration

BOT_CONFIG = {
    # Bot Settings
    'bot_name': 'GameVerse 🎮',
    'description': 'Ultimate Game Bot for Telegram Groups',
    
    # Points Configuration
    'points': {
        'rock_paper_scissors_win': 20,
        'rock_paper_scissors_draw': 10,
        'quiz': 15,
        'emoji_movie': 25,
        'lingogrid': 30,
        'riddles': 50,
        'country_guess': 20,
        'tic_tac_toe': 25,
    },
    
    # Game Settings
    'games': {
        'quiz_per_round': 5,
        'emoji_movies_per_round': 10,
        'riddles_per_round': 10,
        'lingogrid_per_round': 3,
    },
    
    # Leaderboard Settings
    'leaderboard': {
        'top_players': 10,
        'show_rank': True,
    },
    
    # UI Colors (Hex codes)
    'colors': {
        'primary': '#1a1a2e',
        'accent': '#00d4ff',
        'success': '#00ff88',
        'warning': '#ff006e',
        'info': '#ffd60a',
    },
    
    # Message Settings
    'messages': {
        'welcome': 'Welcome to GameVerse! 🎮',
        'help_text': 'Use /games to see all available games!',
        'error': 'Something went wrong. Please try again.',
    }
}

# Database settings
DATABASE_CONFIG = {
    'filename': 'gameverse_db.json',
    'auto_save': True,
    'backup_interval': 3600,  # seconds
}

# Logging settings
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'gameverse.log',
}

import random
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

class TicTacToe:
    """Tic Tac Toe game against AI"""
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.human = 'X'
        self.ai = 'O'
    
    def board_to_string(self):
        """Convert board to string representation"""
        return (
            f"{self.board[0]} | {self.board[1]} | {self.board[2]}\n"
            f"---------\n"
            f"{self.board[3]} | {self.board[4]} | {self.board[5]}\n"
            f"---------\n"
            f"{self.board[6]} | {self.board[7]} | {self.board[8]}"
        )
    
    def is_winner(self, player):
        """Check if player won"""
        win_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(self.board[c[0]] == self.board[c[1]] == self.board[c[2]] == player for c in win_combos)
    
    def get_available_moves(self):
        """Get list of available moves"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def ai_move(self):
        """AI makes a move"""
        available = self.get_available_moves()
        if available:
            # Simple minimax-like strategy
            move = random.choice(available)
            self.board[move] = self.ai
            return move
    
    def get_keyboard(self):
        """Generate game board keyboard"""
        keyboard = []
        for i in range(3):
            row = []
            for j in range(3):
                idx = i * 3 + j
                text = self.board[idx] if self.board[idx] != ' ' else f"{idx+1}"
                row.append(InlineKeyboardButton(text, callback_data=f"ttt_{idx}"))
            keyboard.append(row)
        return InlineKeyboardMarkup(keyboard)


class RockPaperScissors:
    """Rock Paper Scissors game"""
    def __init__(self):
        self.choices = ['Rock', 'Paper', 'Scissors']
    
    def play(self, human_choice):
        """Play one round"""
        human_choice = human_choice.capitalize()
        ai_choice = random.choice(self.choices)
        
        if human_choice == ai_choice:
            return "Draw! 🤝", ai_choice, 10
        elif (human_choice == 'Rock' and ai_choice == 'Scissors' or
              human_choice == 'Paper' and ai_choice == 'Rock' or
              human_choice == 'Scissors' and ai_choice == 'Paper'):
            return "You Won! 🎉", ai_choice, 20
        else:
            return "AI Won! 🤖", ai_choice, 0


class CountryGuess:
    """Country guessing game"""
    def __init__(self):
        self.countries = {
            '🇮🇳': 'India',
            '🇺🇸': 'United States',
            '🇬🇧': 'United Kingdom',
            '🇯🇵': 'Japan',
            '🇨🇦': 'Canada',
            '🇦🇺': 'Australia',
            '🇧🇷': 'Brazil',
            '🇫🇷': 'France',
            '🇩🇪': 'Germany',
            '🇮🇹': 'Italy',
            '🇪🇸': 'Spain',
            '🇲🇪🇽🇮🇨🇴': 'Mexico',
            '🇸🇬': 'Singapore',
            '🇰🇷': 'South Korea',
            '🇳🇿': 'New Zealand',
        }
    
    def get_emoji_question(self):
        """Get random country emoji"""
        emoji = random.choice(list(self.countries.keys()))
        return emoji, self.countries[emoji]
    
    def get_map_question(self):
        """Get country description"""
        descriptions = {
            'India': 'Located in South Asia, known for Taj Mahal',
            'United States': 'Has the world\'s largest economy',
            'Japan': 'Island nation in East Asia, known for anime',
            'Brazil': 'Famous for Amazon rainforest and football',
            'Egypt': 'Home to the Great Pyramids',
        }
        country = random.choice(list(descriptions.keys()))
        return descriptions[country], country


class Quiz:
    """Quiz game with trivia questions"""
    def __init__(self):
        self.questions = [
            {
                'question': 'What is the capital of France?',
                'options': ['London', 'Paris', 'Berlin', 'Madrid'],
                'correct': 'Paris'
            },
            {
                'question': 'What is 2 + 2?',
                'options': ['3', '4', '5', '6'],
                'correct': '4'
            },
            {
                'question': 'Which planet is closest to the sun?',
                'options': ['Venus', 'Mercury', 'Earth', 'Mars'],
                'correct': 'Mercury'
            },
            {
                'question': 'What is the largest ocean?',
                'options': ['Atlantic', 'Indian', 'Pacific', 'Arctic'],
                'correct': 'Pacific'
            },
            {
                'question': 'Who wrote Romeo and Juliet?',
                'options': ['Oscar Wilde', 'William Shakespeare', 'Mark Twain', 'Jane Austen'],
                'correct': 'William Shakespeare'
            },
        ]
        self.current_q = 0
    
    def get_next_question(self):
        """Get next question"""
        if self.current_q < len(self.questions):
            q = self.questions[self.current_q]
            self.current_q += 1
            return q
        return None
    
    def get_keyboard(self):
        """Generate quiz options keyboard"""
        q = self.questions[self.current_q - 1] if self.current_q > 0 else None
        if not q:
            return None
        
        keyboard = []
        for option in q['options']:
            keyboard.append([InlineKeyboardButton(option, callback_data=f"quiz_{option}")])
        return InlineKeyboardMarkup(keyboard)


class EmojiGame:
    """Movie guessing from emojis"""
    def __init__(self):
        self.movies = [
            {'emojis': '🦁👑🐘🦒', 'title': 'The Lion King'},
            {'emojis': '⛸️👸❄️🦌', 'title': 'Frozen'},
            {'emojis': '🦷🐠🌊', 'title': 'Finding Nemo'},
            {'emojis': '💚👹🚽', 'title': 'Shrek'},
            {'emojis': '🎸🕷️🌃', 'title': 'Spider-Man'},
            {'emojis': '⚡👦👨🪄', 'title': 'Harry Potter'},
            {'emojis': '🦵🏃‍♂️💨', 'title': 'Forrest Gump'},
            {'emojis': '🚀🤖💫', 'title': 'Toy Story'},
            {'emojis': '👰💍🏰', 'title': 'Cinderella'},
            {'emojis': '🧟‍♂️🧠💀', 'title': 'The Walking Dead'},
        ]
        self.current = 0
    
    def get_next_movie(self):
        """Get next movie emoji puzzle"""
        if self.current < len(self.movies):
            movie = self.movies[self.current]
            self.current += 1
            return movie['emojis'], movie['title']
        return None, None


class LingoGrid:
    """Word puzzle grid game"""
    def __init__(self):
        self.puzzles = [
            {
                'grid': 'C A R M O U\nF R E Q U A\nR A C K E T\nH O M E L Y',
                'word': {'word': 'MARKET', 'clue': 'Where you shop'},
                'words': ['CAR', 'RACE', 'HOME', 'MARKET']
            },
            {
                'grid': 'B O O K S T\nI C E C R E\nR D P O L E\nD L A N D S',
                'word': {'word': 'BOOKS', 'clue': 'What you read'},
                'words': ['BOOK', 'POLE', 'LAND']
            },
            {
                'grid': 'S T A R L Y\nU N D E R G\nM O O N S T\nC L O U D Y',
                'word': {'word': 'STAR', 'clue': 'Shines at night'},
                'words': ['STAR', 'MOON', 'CLOUD']
            },
        ]
        self.current = 0
    
    def get_puzzle(self):
        """Get next puzzle"""
        if self.current < len(self.puzzles):
            puzzle = self.puzzles[self.current]
            self.current += 1
            return puzzle['grid'], puzzle['word']
        return None, None


class Riddles:
    """Riddles game"""
    def __init__(self):
        self.riddles = [
            {
                'riddle': 'I have cities, but no houses. I have mountains, but no trees. What am I?',
                'answer': 'map'
            },
            {
                'riddle': 'What has a head and a tail but no body?',
                'answer': 'coin'
            },
            {
                'riddle': 'What can run but never walks, has a mouth but never talks?',
                'answer': 'river'
            },
            {
                'riddle': 'What is always coming but never arrives?',
                'answer': 'tomorrow'
            },
            {
                'riddle': 'What has hands but cannot clap?',
                'answer': 'clock'
            },
            {
                'riddle': 'I speak without a mouth and hear without ears. I have a body but never dies. What am I?',
                'answer': 'echo'
            },
            {
                'riddle': 'What gets wetter the more it dries?',
                'answer': 'towel'
            },
            {
                'riddle': 'What has a neck but no head?',
                'answer': 'bottle'
            },
            {
                'riddle': 'The more you take, the more you leave behind. What am I?',
                'answer': 'footsteps'
            },
            {
                'riddle': 'What can be cracked, made, told, and played?',
                'answer': 'joke'
            },
        ]
        self.current = 0
    
    def get_riddle(self):
        """Get next riddle"""
        if self.current < len(self.riddles):
            riddle = self.riddles[self.current]
            self.current += 1
            return riddle['riddle'], riddle['answer']
        return None, None

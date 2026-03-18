import json
import os
from datetime import datetime
from pathlib import Path

class Database:
    """Simple JSON-based database for user data"""
    
    def __init__(self, filename='gameverse_db.json'):
        self.db_file = filename
        self.data = self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, 'r') as f:
                    return json.load(f)
            except:
                return {'users': {}}
        return {'users': {}}
    
    def save_data(self):
        """Save data to JSON file"""
        with open(self.db_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_user(self, user_id, username):
        """Add or update user"""
        user_id = str(user_id)
        if user_id not in self.data['users']:
            self.data['users'][user_id] = {
                'username': username,
                'points': 0,
                'games_played': 0,
                'games_won': 0,
                'joined_date': datetime.now().strftime('%Y-%m-%d'),
                'last_game': None
            }
        self.save_data()
    
    def add_points(self, user_id, points):
        """Add points to user"""
        user_id = str(user_id)
        if user_id in self.data['users']:
            self.data['users'][user_id]['points'] += points
            self.data['users'][user_id]['games_played'] += 1
            if points > 0:
                self.data['users'][user_id]['games_won'] += 1
            self.data['users'][user_id]['last_game'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.save_data()
            return True
        return False
    
    def get_user_stats(self, user_id):
        """Get user statistics"""
        user_id = str(user_id)
        return self.data['users'].get(user_id)
    
    def get_leaderboard(self, limit=10):
        """Get top players leaderboard"""
        users = self.data['users'].values()
        sorted_users = sorted(users, key=lambda x: x['points'], reverse=True)
        
        leaderboard = []
        for user in sorted_users[:limit]:
            # Find user_id from data
            for uid, udata in self.data['users'].items():
                if udata == user:
                    leaderboard.append((uid, user['username'], user['points']))
                    break
        
        return leaderboard
    
    def reset_user_stats(self, user_id):
        """Reset user statistics"""
        user_id = str(user_id)
        if user_id in self.data['users']:
            self.data['users'][user_id]['points'] = 0
            self.data['users'][user_id]['games_played'] = 0
            self.data['users'][user_id]['games_won'] = 0
            self.save_data()
            return True
        return False
    
    def delete_user(self, user_id):
        """Delete user from database"""
        user_id = str(user_id)
        if user_id in self.data['users']:
            del self.data['users'][user_id]
            self.save_data()
            return True
        return False
    
    def get_all_users(self):
        """Get all users"""
        return self.data['users']
    
    def get_user_rank(self, user_id):
        """Get user's rank in leaderboard"""
        user_id = str(user_id)
        leaderboard = self.get_leaderboard(limit=1000)
        
        for rank, (uid, username, points) in enumerate(leaderboard, 1):
            if uid == user_id:
                return rank
        return None

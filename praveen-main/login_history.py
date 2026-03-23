import json
import os

LOGIN_HISTORY_FILE = os.path.join(os.path.dirname(__file__), 'login_history.json')

def load_login_history():
    """Load login history from file"""
    if os.path.exists(LOGIN_HISTORY_FILE):
        try:
            with open(LOGIN_HISTORY_FILE, 'r') as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except Exception:
            return []
    return []

def save_login_history(history):
    """Save login history to file"""
    with open(LOGIN_HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=4)

def add_login_record(username, email, full_name, login_time, ip_address='Unknown'):
    """Add a login record to history"""
    history = load_login_history()
    record = {
        'username': username,
        'email': email,
        'full_name': full_name,
        'login_time': login_time,
        'ip_address': ip_address,
        'action': 'login'
    }
    history.insert(0, record)  # Add to beginning (most recent first)
    # Keep only last 100 records
    if len(history) > 100:
        history = history[:100]
    save_login_history(history)

def add_logout_record(username, logout_time):
    """Add a logout record to history"""
    history = load_login_history()
    record = {
        'username': username,
        'logout_time': logout_time,
        'action': 'logout'
    }
    history.insert(0, record)
    if len(history) > 100:
        history = history[:100]
    save_login_history(history)

def get_user_login_count(username):
    """Get total login count for a user"""
    history = load_login_history()
    return sum(1 for r in history if r.get('username') == username and r.get('action') == 'login')

def get_recent_logins(limit=10):
    """Get recent login records"""
    history = load_login_history()
    logins = [r for r in history if r.get('action') == 'login']
    return logins[:limit]

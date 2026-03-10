from datetime import datetime, timedelta
from app.models import CaffeineLog

def calculate_daily_limit(user):
    """
    Calculate dynamic daily limit based on weight, sensitivity, and history.
    """
    # 1. Base Limit: 6mg per kg of body weight (Standard safety guideline)
    base_limit = user.weight * 6.0
    
    # 2. Sensitivity Multiplier
    if user.sensitivity == 'low':
        multiplier = 1.2  # High tolerance
    elif user.sensitivity == 'high':
        multiplier = 0.6  # Sensitive
    else:
        multiplier = 1.0  # Normal

    # 3. Dynamic Adjustment based on recent history (Last 3 days)
    # If user consistently drinks near their limit, slightly increase tolerance (up to 10%)
    # This simulates 'building tolerance'
    recent_logs = CaffeineLog.query.filter(
        CaffeineLog.user_id == user.id,
        CaffeineLog.timestamp >= datetime.utcnow() - timedelta(days=3)
    ).all()

    if recent_logs:
        total_intake = sum(log.caffeine_mg for log in recent_logs)
        avg_daily = total_intake / 3.0
        
        # If averaging > 80% of current base, increase tolerance slightly
        if avg_daily > (base_limit * multiplier * 0.8):
            multiplier *= 1.05

    # 4. Time Penalty (preserved from original logic)
    hour = datetime.now().hour
    time_factor = 1.0
    if hour >= 20:
        time_factor = 0.75
    elif hour >= 18:
        time_factor = 0.85
    elif hour >= 14:
        time_factor = 0.9

    final_limit = base_limit * multiplier * time_factor
    return round(final_limit, 1)

def get_tolerance_level(user):
    """Returns a string describing the user's tolerance calculation base."""
    base = user.weight * 6.0
    if user.sensitivity == 'low':
        return f"High ({round(base * 1.2)} mg baseline)"
    elif user.sensitivity == 'high':
        return f"Sensitive ({round(base * 0.6)} mg baseline)"
    else:
        return f"Normal ({round(base)} mg baseline)"

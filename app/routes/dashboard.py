from flask import Blueprint, render_template
from flask_login import login_required, current_user
from datetime import datetime
from app import db
from app.models import CaffeineLog
from app.services.drink_data import EnergyDrink
from app.services.caffeine_calc import calculate_daily_limit, get_tolerance_level

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/")
@login_required
def home():
    today = datetime.utcnow().date()
    # Get logs for today
    logs = CaffeineLog.query.filter(
        CaffeineLog.user_id == current_user.id,
        db.func.date(CaffeineLog.timestamp) == today
    ).all()
    
    total_caffeine = sum(log.caffeine_mg for log in logs)
    limit = calculate_daily_limit(current_user)
    tolerance_info = get_tolerance_level(current_user)
    
    drinks = EnergyDrink.query.all()
    
    return render_template("dashboard.html", 
                           total=round(total_caffeine, 1), 
                           limit=limit, 
                           tolerance=tolerance_info,
                           history=logs,
                           drinks=drinks)

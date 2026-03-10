from flask import Blueprint, render_template
from flask_login import login_required, current_user
from datetime import datetime
from app.models import CaffeineLog
from app import db
from app.services.health_analyzer import HealthAnalyzer

health_bp = Blueprint("health", __name__, url_prefix="/health")

@health_bp.route("/")
@login_required
def tips():
    today = datetime.utcnow().date()
    logs = CaffeineLog.query.filter(
        CaffeineLog.user_id == current_user.id,
        db.func.date(CaffeineLog.timestamp) == today
    ).all()
    
    daily_intake = sum(log.caffeine_mg for log in logs)
    last_log = logs[-1] if logs else None
    
    analyzer = HealthAnalyzer(current_user)
    risk_level, risk_msg = analyzer.assess_risk(daily_intake)
    load = analyzer.calculate_load(daily_intake)
    predicted_tolerance = analyzer.predict_tolerance()
    
    advice = analyzer.generate_advice(daily_intake)
    
    sleep_risk, sleep_msg = 0, "No data"
    sleep_risk, sleep_msg = 0, "No data"
    if last_log:
         sleep_risk, sleep_msg = analyzer.predict_sleep_disruption(last_log.timestamp, daily_intake)
    
    analysis = {
        "risk_level": risk_level,
        "risk_msg": risk_msg,
        "load": load,
        "advice": advice,
        "sleep_risk": sleep_risk,
        "sleep_msg": sleep_msg,
        "daily_intake": daily_intake,
        "tolerance": predicted_tolerance
    }

    import random
    all_tips = [
        "Drink water with every caffeine dose to prevent crash.",
        "L-Theanine (found in tea) pairs well with caffeine for smooth focus.",
        "Wait 90 minutes after waking up before your first coffee to maximize cortisol usage.",
        "Caffeine has a 5-hour half-life. 400mg at noon = 200mg at 5 PM.",
        "Cycling off for a week resets your adenosine receptors effectively.",
        "Dark roast coffee actually has slightly LESS caffeine than light roast.",
        "Cold brew is less acidic and easier on the stomach."
    ]
    daily_tips = random.sample(all_tips, 3)

    return render_template("health.html", analysis=analysis, tips=daily_tips)

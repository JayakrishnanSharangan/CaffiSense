from flask import Blueprint, render_template
from flask_login import login_required

knowledge_bp = Blueprint("knowledge", __name__, url_prefix="/knowledge")

@knowledge_bp.route("/")
@login_required
def daily():
    full_news_items = [
        {"headline": "Monster's New 'Bad Apple' Flavor Drops", "date": "2024-05-20", "summary": "The newest addition to the Juiced line is hitting shelves. Tastes like crisp apple with that classic Monster kick."},
        {"headline": "Caffeine & Gaming Performance", "date": "2024-06-15", "summary": "Studies show 150mg of caffeine can improve reaction time by up to 12% in FPS games. Don't overdo it or jitter aim will set in."},
        {"headline": "Ghost Energy vs. Reign", "date": "2024-07-01", "summary": "The battle for high-stim dominance continues. Reign Total Body Fuel offers BCAAs, while Ghost focuses on Nootropics."},
        {"headline": "FDA's New Guidance on 'High Caffeine'", "date": "2024-07-10", "summary": "Regulatory bodies are looking closely at drinks exceeding 300mg per can. What this means for your favorite pre-workout in a can."},
        {"headline": "L-Theanine: The Crash Preventer?", "date": "2024-07-15", "summary": "Combining caffeine with L-Theanine might be the secret to smooth focus without the anxiety. Green tea has it naturally."},
        {"headline": "The Rise of Nootropic Energy", "date": "2024-07-20", "summary": "Alpha-GPC and Lion's Mane are becoming standard ingredients. Are they worth the hype or just marketing fluff?"},
        {"headline": "Hydration is Key for Energy", "date": "2024-08-01", "summary": "Caffeine is a diuretic. For every energy drink, aim for 16oz of water to maintain peak cognitive function."}
    ]
    
    # Simple daily rotation: Shift the list based on the day of the year
    import random
    random.shuffle(full_news_items)
    daily_feed = full_news_items[:5]
    
    return render_template("knowledge.html", news=daily_feed)

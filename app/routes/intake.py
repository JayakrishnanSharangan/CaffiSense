from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from app.models import CaffeineLog
from app import db

intake_bp = Blueprint("intake", __name__)

@intake_bp.route("/intake", methods=["GET", "POST"])
@login_required
def intake():
    if request.method == "POST":
        log = CaffeineLog(
            user_id=current_user.id,
            source=request.form["source"],
            caffeine_mg=float(request.form["caffeine_mg"])
        )
        db.session.add(log)
        db.session.commit()
        return redirect(url_for("dashboard.home"))
    return render_template("intake.html")

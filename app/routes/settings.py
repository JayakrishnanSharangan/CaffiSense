from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import CaffeineLog
from app import db

settings_bp = Blueprint("settings", __name__, url_prefix="/settings")

@settings_bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        # Handle Profile Update
        if "update_profile" in request.form:
            try:
                current_user.weight = float(request.form["weight"])
                current_user.height = int(request.form["height"])
                current_user.sensitivity = request.form["sensitivity"]
                current_user.activity_level = request.form["activity_level"]
                db.session.commit()
                flash("Profile updated successfully!", "success")
            except ValueError:
                flash("Invalid input data.", "error")
        
        # Handle History Reset
        elif "reset_history" in request.form:
            logs = CaffeineLog.query.filter_by(user_id=current_user.id).delete()
            db.session.commit()
            flash(f"Nuclear Option Executed: {logs} logs deleted.", "warning")
            
        return redirect(url_for("settings.index"))

    return render_template("settings.html", user=current_user)

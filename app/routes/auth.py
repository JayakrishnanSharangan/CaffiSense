from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_user, logout_user
from app.models import User
from app import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form["email"]).first()
        if user and user.check_password(request.form["password"]):
            login_user(user)
            return redirect(url_for("dashboard.home"))
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        existing_user = User.query.filter_by(email=email).first()
        
        if existing_user:
            return render_template("register.html", error="Email already registered. Please login.")
            
        user = User(
            email=email, 
            age=int(request.form["age"]),
            weight=float(request.form["weight"]),
            height=int(request.form["height"]),
            activity_level=request.form["activity_level"],
            sensitivity=request.form["sensitivity"]
        )
        user.set_password(request.form["password"])
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("auth.login"))
    return render_template("register.html")

@auth_bp.route("/logout-confirm")
def logout_confirm():
    return render_template("logout_confirm.html")

@auth_bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))

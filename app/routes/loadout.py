from flask import Blueprint, render_template
from flask_login import login_required
from app.services.api_client import get_local_catalog

loadout_bp = Blueprint("loadout", __name__, url_prefix="/loadout")

@loadout_bp.route("/")
@login_required
def catalog():
    # Fetch validated loadout data
    local_drinks = get_local_catalog()
    return render_template("loadout.html", local_drinks=local_drinks)

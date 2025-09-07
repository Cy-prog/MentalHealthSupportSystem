from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import MoodEntry


moods_bp = Blueprint("moods", __name__)


@moods_bp.route("/", methods=["POST"])
def create_mood():
    data = request.get_json()
    mood = MoodEntry(user_id=data.get("user_id"), emoji=data["emoji"], notes=data.get("notes"))
    db.session.add(mood)
    db.session.commit()
    return jsonify({"id": mood.id}), 201
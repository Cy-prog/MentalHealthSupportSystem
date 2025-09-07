from flask import Blueprint, jsonify


admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/stats", methods=["GET"])
def stats():
    return jsonify({"users": 10, "mood_entries": 25, "chats": 100})
from flask import Blueprint, jsonify


resources_bp = Blueprint("resources", __name__)


@resources_bp.route("/", methods=["GET"])
def get_resources():
    # stub list
    resources = [
        {"id":1, "title":"Meditation Audio", "type":"audio", "url":"/static/meditation.mp3"},
        {"id":2, "title":"Motivational Article", "type":"article", "url":"https://example.com/article"}
   ]
    return jsonify(resources)
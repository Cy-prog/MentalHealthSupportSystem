from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import ConversationLog


chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/", methods=["POST"])
def chat():
    msg = request.json.get("message","").lower()
    reply = "Tell me more."
    intent = "general"
    if "exam" in msg or "stress" in msg:
        reply = "Take deep breaths and break study into 25-min chunks."
        intent = "stress"
    elif "suicide" in msg or "kill myself" in msg:
        reply = "I'm sorry you feel this way. Please reach out to a helpline immediately: 1800-599-0019."
        intent = "safety"
    log = ConversationLog(message_from_user=msg, bot_response=reply, intent=intent)
    db.session.add(log)
    db.session.commit()
    return jsonify({"reply": reply, "intent": intent})  
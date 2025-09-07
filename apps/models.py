from .extensions import db
import uuid
from datetime import datetime


def _uuid():
    return str(uuid.uuid4())

class User(db.Model):
  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
  email = db.Column(db.String, unique=True, nullable=False)
  password_hash = db.Column(db.String, nullable=False)
  role = db.Column(db.String, default="student")
  created_at = db.Column(db.DateTime, default=datetime.utcnow)


class MoodEntry(db.Model):
  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
  user_id = db.Column(db.String, db.ForeignKey("user.id"))
  emoji = db.Column(db.Integer, nullable=False)
  notes = db.Column(db.Text)
  created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ConversationLog(db.Model):
  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
  user_id = db.Column(db.String, db.ForeignKey("user.id"), nullable=True)
  message_from_user = db.Column(db.Text)
  bot_response = db.Column(db.Text)
  intent = db.Column(db.String)
  timestamp = db.Column(db.DateTime, default=datetime.utcnow)

  class Resource(db.Model):
    id = db.Column(db.String, primary_key=True, default=_uuid)
    title = db.Column(db.String, nullable=False)
    type = db.Column(db.String, nullable=False)  # audio|article|video
    url = db.Column(db.String, nullable=False)
    tags = db.Column(db.String, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

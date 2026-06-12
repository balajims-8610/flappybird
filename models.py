"""
models.py

Database Models:
- User
- Score
- GameSession
"""

from datetime import datetime

from app import db


# ==========================================================
# User Model
# ==========================================================

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(64),
        unique=True,
        nullable=False,
        index=True
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    last_seen = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    scores = db.relationship(
        "Score",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="dynamic"
    )

    sessions = db.relationship(
        "GameSession",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    def best_score(self):

        best = (
            self.scores
            .order_by(Score.value.desc())
            .first()
        )

        return best.value if best else 0

    def to_dict(self):

        return {
            "id": self.id,
            "username": self.username,
            "best_score": self.best_score(),
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"<User {self.username}>"



# ==========================================================
# Score Model
# ==========================================================

class Score(db.Model):

    __tablename__ = "scores"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    value = db.Column(
        db.Integer,
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    session_id = db.Column(
        db.Integer,
        db.ForeignKey("game_sessions.id"),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True
    )

    user = db.relationship(
        "User",
        back_populates="scores"
    )

    session = db.relationship(
        "GameSession",
        back_populates="scores"
    )

    __table_args__ = (
        db.Index(
            "idx_scores_value_desc",
            value.desc()
        ),
    )

    def to_dict(self):

        return {
            "id": self.id,
            "value": self.value,
            "username": (
                self.user.username
                if self.user
                else "anonymous"
            ),
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return (
            f"<Score {self.value} "
            f"user_id={self.user_id}>"
        )



# ==========================================================
# Game Session Model
# ==========================================================

class GameSession(db.Model):

    __tablename__ = "game_sessions"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    started_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    ended_at = db.Column(
        db.DateTime,
        nullable=True
    )

    duration_seconds = db.Column(
        db.Integer,
        nullable=True
    )

    user_agent = db.Column(
        db.String(255),
        nullable=True
    )

    user = db.relationship(
        "User",
        back_populates="sessions"
    )

    scores = db.relationship(
        "Score",
        back_populates="session"
    )

    def to_dict(self):

        return {
            "id": self.id,
            "user_id": self.user_id,
            "started_at": self.started_at.isoformat(),
            "ended_at": (
                self.ended_at.isoformat()
                if self.ended_at
                else None
            ),
            "duration_seconds": self.duration_seconds,
        }

    def __repr__(self):
        return (
            f"<GameSession "
            f"{self.id} "
            f"user_id={self.user_id}>"
        )
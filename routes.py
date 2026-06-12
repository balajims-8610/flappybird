"""
routes.py

Flask Routes and REST APIs
"""

from datetime import datetime

from flask import (
    Blueprint,
    jsonify,
    render_template,
    request,
    abort
)

from sqlalchemy.exc import IntegrityError

from app import db
from models import User, Score, GameSession


# ==========================================================
# Blueprints
# ==========================================================

main_bp = Blueprint(
    "main",
    __name__
)

api_bp = Blueprint(
    "api",
    __name__
)


# ==========================================================
# Main Pages
# ==========================================================

@main_bp.route("/")
def index():
    """
    Main Flappy Bird page
    """
    return render_template("index.html")


@main_bp.route("/leaderboard")
def leaderboard():

    top_scores = (
        db.session.query(
            Score,
            User
        )
        .join(
            User,
            Score.user_id == User.id
        )
        .order_by(
            Score.value.desc()
        )
        .limit(20)
        .all()
    )

    return render_template(
        "leaderboard.html",
        scores=top_scores
    )


# ==========================================================
# Health Check
# ==========================================================

@api_bp.route("/health")
def health_check():

    try:

        db.session.execute(
            db.text("SELECT 1")
        )

        db_status = "ok"

    except Exception as e:

        return jsonify(
            {
                "status": "unhealthy",
                "database": str(e)
            }
        ), 503

    return jsonify(
        {
            "status": "healthy",
            "database": db_status,
            "timestamp": datetime.utcnow().isoformat()
        }
    ), 200


# ==========================================================
# User API
# ==========================================================

@api_bp.route(
    "/users",
    methods=["POST"]
)
def create_or_get_user():

    data = request.get_json(
        silent=True
    )

    if not data:
        abort(
            400,
            description="Request body required"
        )

    username = (
        data.get("username", "")
        .strip()
    )

    if not username:
        abort(
            400,
            description="username required"
        )

    username = username[:64]

    user = User.query.filter_by(
        username=username
    ).first()

    if not user:

        user = User(
            username=username
        )

        db.session.add(user)

        try:

            db.session.commit()

        except IntegrityError:

            db.session.rollback()

            user = User.query.filter_by(
                username=username
            ).first()

    return jsonify(
        {
            "user": user.to_dict()
        }
    ), 200


# ==========================================================
# Start Session
# ==========================================================

@api_bp.route(
    "/sessions/start",
    methods=["POST"]
)
def start_session():

    data = request.get_json(
        silent=True
    )

    if not data:
        abort(
            400,
            description="user_id required"
        )

    user_id = data.get(
        "user_id"
    )

    if not user_id:
        abort(
            400,
            description="user_id required"
        )

    user = db.session.get(
        User,
        user_id
    )

    if not user:
        abort(
            404,
            description="User not found"
        )

    session = GameSession(
        user_id=user.id,
        user_agent=request.headers.get(
            "User-Agent",
            ""
        )[:255]
    )

    db.session.add(session)

    db.session.commit()

    return jsonify(
        {
            "session_id": session.id
        }
    ), 201


# ==========================================================
# End Session
# ==========================================================

@api_bp.route(
    "/sessions/<int:session_id>/end",
    methods=["POST"]
)
def end_session(session_id):

    data = request.get_json(
        silent=True
    )

    if not data:
        abort(
            400,
            description="score required"
        )

    score_value = data.get(
        "score"
    )

    if score_value is None:
        abort(
            400,
            description="score required"
        )

    session = db.session.get(
        GameSession,
        session_id
    )

    if not session:
        abort(
            404,
            description="Session not found"
        )

    now = datetime.utcnow()

    session.ended_at = now

    session.duration_seconds = int(
        (
            now - session.started_at
        ).total_seconds()
    )

    score = Score(
        value=int(score_value),
        user_id=session.user_id,
        session_id=session.id
    )

    db.session.add(score)

    db.session.commit()

    return jsonify(
        {
            "message": "Game completed",
            "score": score.to_dict(),
            "duration_seconds":
                session.duration_seconds
        }
    ), 200


# ==========================================================
# Leaderboard API
# ==========================================================

@api_bp.route("/leaderboard")
def get_leaderboard():

    mode = request.args.get(
        "mode",
        "alltime"
    )

    limit = min(
        int(
            request.args.get(
                "limit",
                20
            )
        ),
        100
    )

    if mode == "personal":

        user_id = request.args.get(
            "user_id",
            type=int
        )

        if not user_id:

            abort(
                400,
                description=(
                    "user_id required "
                    "for personal mode"
                )
            )

        scores = (
            Score.query
            .filter_by(
                user_id=user_id
            )
            .order_by(
                Score.value.desc()
            )
            .limit(limit)
            .all()
        )

    else:

        scores = (
            Score.query
            .order_by(
                Score.value.desc()
            )
            .limit(limit)
            .all()
        )

    return jsonify(
        {
            "leaderboard": [
                score.to_dict()
                for score in scores
            ],
            "total": len(scores),
            "mode": mode
        }
    ), 200


# ==========================================================
# Error Handlers
# ==========================================================

@api_bp.errorhandler(400)
@api_bp.errorhandler(404)
@api_bp.errorhandler(500)
def handle_error(error):

    return jsonify(
        {
            "error": str(error)
        }
    ), error.code
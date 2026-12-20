from flask import Blueprint

bp = Blueprint("routing", __name__)


@bp.route("/health")
def health():
    """Tiny endpoint that proves the app is up."""
    return {"status": "ok"}, 200

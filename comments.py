from flask import Blueprint, request, jsonify
from app import db
from models import Comment

comments_bp = Blueprint("comments", __name__)

# CREATE
@comments_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    data = request.json
    comment = Comment(content=data["content"], task_id=task_id)
    db.session.add(comment)
    db.session.commit()
    return jsonify({"id": comment.id, "content": comment.content}), 201

# READ
@comments_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return jsonify([{"id": c.id, "content": c.content} for c in comments])

# UPDATE
@comments_bp.route("/comments/<int:id>", methods=["PUT"])
def update_comment(id):
    comment = Comment.query.get_or_404(id)
    comment.content = request.json["content"]
    db.session.commit()
    return jsonify({"message": "Updated"})

# DELETE
@comments_bp.route("/comments/<int:id>", methods=["DELETE"])
def delete_comment(id):
    comment = Comment.query.get_or_404(id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Deleted"})

from flask import request, jsonify, Blueprint
from modules.comments.services.comment_service import CommentService


class CommentRouter:

    @staticmethod
    def create_route(blueprint: Blueprint) -> Blueprint:

        @blueprint.route("/tasks/<int:task_id>/comments", methods=["POST"])
        def add_comment(task_id):
            data = request.get_json()
            comment = CommentService.create_comment(
                task_id=task_id,
                content=data.get("content")
            )
            return jsonify(comment), 201

        @blueprint.route("/tasks/<int:task_id>/comments", methods=["GET"])
        def get_comments(task_id):
            comments = CommentService.get_comments(task_id)
            return jsonify(comments), 200

        @blueprint.route("/comments/<int:comment_id>", methods=["PUT"])
        def update_comment(comment_id):
            data = request.get_json()
            comment = CommentService.update_comment(
                comment_id=comment_id,
                content=data.get("content")
            )
            return jsonify(comment), 200

        @blueprint.route("/comments/<int:comment_id>", methods=["DELETE"])
        def delete_comment(comment_id):
            CommentService.delete_comment(comment_id)
            return jsonify({"message": "Comment deleted"}), 200

        return blueprint

class CommentService:

    @staticmethod
    def create_comment(task_id: int, content: str):
        # TODO: replace with DB logic
        return {
            "id": 1,
            "task_id": task_id,
            "content": content
        }

    @staticmethod
    def get_comments(task_id: int):
        return []

    @staticmethod
    def update_comment(comment_id: int, content: str):
        return {
            "id": comment_id,
            "content": content
        }

    @staticmethod
    def delete_comment(comment_id: int):
        return True

def test_create_comment(client):
    response = client.post(
        "/api/tasks/1/comments",
        json={"content": "Test comment"}
    )

    assert response.status_code == 201
    data = response.get_json()
    assert data["content"] == "Test comment"
    assert data["task_id"] == 1
    assert "id" in data


def test_get_comments(client):
    client.post(
        "/api/tasks/1/comments",
        json={"content": "Another comment"}
    )

    response = client.get("/api/tasks/1/comments")

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert isinstance(data, list)



def test_update_comment(client):
    create = client.post(
        "/api/tasks/1/comments",
        json={"content": "Old content"}
    )
    comment_id = create.get_json()["id"]

    response = client.put(
        f"/api/comments/{comment_id}",
        json={"content": "Updated content"}
    )

    assert response.status_code == 200
    data = response.get_json()
    assert data["content"] == "Updated content"


def test_delete_comment(client):
    create = client.post(
        "/api/tasks/1/comments",
        json={"content": "Delete me"}
    )
    comment_id = create.get_json()["id"]

    response = client.delete(f"/api/comments/{comment_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Comment deleted"

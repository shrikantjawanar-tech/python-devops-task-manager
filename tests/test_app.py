from unittest.mock import patch, MagicMock
from app import app


def test_home_page():
    app.config["TESTING"] = True

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = [
        {
            "id": 1,
            "task_name": "Learn Python DevOps",
            "status": "Pending"
        }
    ]

    with patch("app.get_db_connection", return_value=mock_connection):
        client = app.test_client()
        response = client.get("/")

    assert response.status_code == 200
    assert b"Learn Python DevOps" in response.data

    mock_connection.close.assert_called_once()

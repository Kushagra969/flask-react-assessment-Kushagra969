import os
import sys
import pytest
from flask import Flask

# ---------------------------------------------------------
# Add backend (src/apps/backend) to Python path
# This allows imports like: modules.comments.*
# ---------------------------------------------------------

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../src/apps/backend")
)

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# ---------------------------------------------------------
# Now this import WILL work
# ---------------------------------------------------------

from modules.comments.rest_api.comment_rest_api_server import CommentRestApiServer


@pytest.fixture
def client():
    app = Flask(__name__)

    app.register_blueprint(
        CommentRestApiServer.create(),
        url_prefix="/api"
    )

    app.testing = True

    with app.test_client() as client:
        yield client

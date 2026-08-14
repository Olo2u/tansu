"""Main entry point for the FastAPI server."""

import os
from tansu.events.app import create_app

import utils.transport
import utils.session
env = os.getenv("ENV", "production")
debug = True if env == "testing" else False
app = create_app(debug=debug)

"""
CineMatch AI — Entry Point
Execution: main.py → src/01_AppFactory.py → src/02_Routes.py

Starts the Flask server on port 5002.
"""
import os
from importlib import import_module


create_app = import_module("src.01_AppFactory").create_app

app = create_app()

if __name__ == "__main__":
    # The debugger can run any code, so it is off by default and only for this computer.
    debug = os.environ.get("FLASK_DEBUG") == "1"
    app.run(host="127.0.0.1" if debug else os.environ.get("HOST", "127.0.0.1"), port=5002, debug=debug)

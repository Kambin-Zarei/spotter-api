import os

from dotenv import load_dotenv

from app import create_app

load_dotenv()
app = create_app()

if __name__ == "__main__":
    app.run(
        port=os.environ.get("FLASK_RUN_PORT"), debug=os.environ.get("PROFILE") != "prod"
    )

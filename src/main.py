from flask import Flask
from metadata import package_data

NAME : str = package_data["name"]

app = Flask(__name__)

@app.route("/")
def hello_world() -> None:
    return f"Hello world from {NAME}."
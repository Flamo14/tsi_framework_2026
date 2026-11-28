from flask import Flask
from auth import auth_bp

app = Flask(__name__)

# Register the blueprint
app.register_blueprint(auth_bp)


@app.route('/')
def home():
    return "Home Page"


if __name__ == '__main__':
    app.run(debug=True)



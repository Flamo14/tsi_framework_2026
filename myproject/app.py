from flask import Flask, render_template, url_for
from auth import auth_bp

app = Flask(__name__)

# Register the blueprint
app.register_blueprint(auth_bp)


@app.route('/')
def home():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)


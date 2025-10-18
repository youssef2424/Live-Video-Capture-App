from flask import Flask, render_template

def create_app():
    app = Flask(__name__, static_folder='static')

    @app.route("/")
    def home_route():
        return render_template("home.html")

    @app.route("/video_capture")
    def video_capture_route():
        return render_template("video_capture.html")

    return app

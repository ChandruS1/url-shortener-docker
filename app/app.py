from flask import Flask, request, redirect, render_template
import redis
import string
import random

app = Flask(__name__)

r = redis.Redis(host="redis", port=6379, decode_responses=True)

def generate_key(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def home():
    short_url = None

    if request.method == "POST":
        url = request.form["url"]
        key = generate_key()
        r.set(key, url)
        short_url = f"http://localhost:5005/{key}"

    return render_template("index.html", short_url=short_url)

@app.route("/<key>")
def redirect_url(key):
    url = r.get(key)
    if url:
        return redirect(url)
    return "URL not found", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
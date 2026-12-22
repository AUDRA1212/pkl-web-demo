from flask import Flask, request, make_response

app = Flask(__name__)


@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Portal Demo PKL</title></head>
    <body>
        <h1>Portal Web Demo PKL</h1>
        <p>Aplikasi web sederhana untuk uji coba pipeline GitHub -> Scanner -> DefectDojo.</p>
        <ul>
            <li><a href="/about">Tentang</a></li>
            <li><a href="/login">Login</a></li>
            <li><a href="/search?q=halo">Pencarian</a></li>
        </ul>
    </body>
    </html>
    """


@app.route("/about")
def about():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Tentang - Portal Demo</title></head>
    <body>
        <h2>Tentang Aplikasi</h2>
        <p>Versi demo internal untuk pengujian OWASP ZAP, Trivy, Nmap, dan OpenVAS.</p>
        <a href="/">Kembali</a>
    </body>
    </html>
    """


@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        resp = make_response(f"<p>Selamat datang, {username} (mode demo)</p><a href='/'>Home</a>")
        # Sengaja tanpa flag HttpOnly/Secure untuk uji coba temuan OWASP ZAP
        resp.set_cookie("demo_session", "pkl-session-123")
        return resp
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Login - Portal Demo</title></head>
    <body>
        <h2>Login Demo</h2>
        {message}
        <form method="POST" action="/login">
            <label>Username: <input type="text" name="username" /></label><br/>
            <label>Password: <input type="password" name="password" /></label><br/>
            <button type="submit">Masuk</button>
        </form>
        <a href="/">Kembali</a>
    </body>
    </html>
    """


@app.route("/search")
def search():
    query = request.args.get("q", "")
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Pencarian</title></head>
    <body>
        <h2>Hasil Pencarian</h2>
        <p>Kata kunci: {query}</p>
        <a href="/">Kembali</a>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)

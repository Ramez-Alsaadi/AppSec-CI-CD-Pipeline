
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>DAST Demo Application</title>
        </head>
        <body>
            <h1>DAST Security Testing Lab</h1>
            <p>This application is created for automated security testing.</p>
        </body>
    </html>
    """

@app.route("/about")
def about():
    return "<h1>About DAST Demo</h1><p>Security testing environment.</p>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
# TEST SECRET - DO NOT USE IN REAL CODE
aws_secret_access_key = "wJalrXUtnFEMI/K7MDENG/bpxRfiCYEXAMPLEKEY"

"""할 일 웹앱 (Flask)

서버는 화면(HTML)만 보내주고, 할 일 데이터는 브라우저 localStorage에 저장합니다.
서버가 파일에 쓰지 않으므로 Vercel 같은 서버리스 환경에서도 그대로 동작합니다.
"""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

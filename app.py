"""할 일 웹앱 (Flask)

서버는 화면(HTML)만 보내주고, 할 일 데이터는 브라우저 localStorage에 저장합니다.
서버가 파일에 쓰지 않으므로 Vercel 같은 서버리스 환경에서도 그대로 동작합니다.

이 파일을 더블클릭하면 서버가 켜지고 브라우저가 자동으로 열립니다.
"""
import socket
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HOST, PORT = "127.0.0.1", 5000
URL = f"http://{HOST}:{PORT}"


def _ensure_flask():
    """더블클릭으로 실행했는데 Flask가 없으면, 프로젝트 전용 파이썬(.venv)으로 다시 실행합니다."""
    try:
        import flask  # noqa: F401
        return
    except ImportError:
        pass

    venv_python = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    if venv_python.exists() and Path(sys.executable).resolve() != venv_python.resolve():
        sys.exit(subprocess.call([str(venv_python), str(Path(__file__).resolve())]))

    # .venv가 없으면 지금 파이썬에 Flask를 설치합니다 (처음 한 번만).
    print("Flask를 설치하는 중입니다... (처음 한 번만)")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(BASE_DIR / "requirements.txt")])


if __name__ == "__main__":
    _ensure_flask()

from flask import Flask, render_template  # noqa: E402

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


def _port_in_use():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex((HOST, PORT)) == 0


def main():
    if _port_in_use():
        # 이미 켜져 있으면 서버를 또 켜지 않고 브라우저만 엽니다.
        print(f"이미 실행 중입니다. 브라우저에서 {URL} 을 엽니다.")
        webbrowser.open(URL)
        return

    print("=" * 50)
    print(" 할 일 앱이 실행되었습니다.")
    print(f" 접속 주소: {URL}")
    print(" 종료하려면 이 창을 닫거나 Ctrl + C 를 누르세요.")
    print("=" * 50)
    threading.Timer(1.0, lambda: webbrowser.open(URL)).start()
    app.run(host=HOST, port=PORT, debug=False)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # 더블클릭 실행 시 오류가 나도 창이 바로 닫히지 않도록
        print(f"\n오류가 발생했습니다: {e}")
        input("Enter 키를 누르면 창이 닫힙니다...")

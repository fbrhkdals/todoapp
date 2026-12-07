"""Vercel 진입점: 프로젝트 루트의 app.py에 있는 Flask 앱을 그대로 내보냅니다."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import app  # noqa: E402,F401

# gunicorn_conf.py

import multiprocessing

# App ka entry point: (main.py me "app" banaya hai)
wsgi_app = "main:app"

# Workers = CPU count × 2 + 1
workers = multiprocessing.cpu_count() * 2 + 1

# Uvicorn worker use karna hai (FastAPI ke liye required)
worker_class = "uvicorn.workers.UvicornWorker"

# Timeout (seconds) -> agar request zyada der le to kill kar de
timeout = 120

# Bind address
bind = "0.0.0.0:8000"

# Logs
accesslog = "-"
errorlog = "-"

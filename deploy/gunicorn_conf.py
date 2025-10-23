import multiprocessing, os

bind = f"0.0.0.0:{os.getenv('PORT', '8000')}"
backlog = 2048

workers = int(os.getenv('WORKERS', multiprocessing.cpu_count() * 2 + 1))
worker_class = 'uvicorn.workers.UvicornWorker'
worker_connections = 1000
timeout = int(os.getenv('TIMEOUT', 120))
keepalive = 10

# recycle workers to avoid memory creep
max_requests = 1000
max_requests_jitter = 50

accesslog = '-'
errorlog = '-'
loglevel = 'info'
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

proc_name = 'heart-disease-api'
daemon = False
pidfile = '/tmp/gunicorn.pid'
user = 'appuser'
group = 'appuser'

preload_app = True

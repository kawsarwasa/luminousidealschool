"""Optional one-process demo cluster. Never initdb against an existing data directory."""
from contextlib import contextmanager
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import tempfile



def postgres_bin():
    suffix = ".exe" if os.name == "nt" else ""
    candidates = []
    if shutil.which("initdb"):
        candidates.append(Path(shutil.which("initdb")).parent)
    if os.name == "nt":
        root = Path(os.getenv("ProgramFiles", r"C:\Program Files")) / "PostgreSQL"
        candidates.extend(root / str(v) / "bin" for v in (16, 17, 18))
    else:
        candidates.extend(Path("/usr/lib/postgresql")/str(v)/"bin" for v in (16, 17, 18))
    for folder in candidates:
        bins = [folder/(tool+suffix) for tool in ("initdb", "pg_ctl")]
        if all(path.is_file() for path in bins):
            return bins
    raise SystemExit("Install PostgreSQL 16 with command line tools or add its bin directory to PATH.")


@contextmanager
def temporary_cluster():
    initdb, ctl = postgres_bin()
    with tempfile.TemporaryDirectory(prefix="luminous_preview_") as folder:
        path = Path(folder)
        data = path / "cluster"
        password = secrets.token_urlsafe(32)
        user = "demo_owner"
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        env = {key: value for key, value in os.environ.items() if not key.startswith("PG")}
        def run(*args):
            subprocess.run(list(map(str,args)), check=True, stdout=subprocess.DEVNULL,
                           env=env, cwd=path)
        with tempfile.NamedTemporaryFile(dir=path, delete=False) as secret:
            secret.write(password.encode("ascii")+b"\n")
        try:
            run(initdb, "-D", data, "--encoding=UTF8", "--locale=C", "--auth=scram-sha-256",
                "-U", user, "--pwfile", secret.name)
        finally:
            Path(secret.name).unlink()
        with (data/"postgresql.conf").open("a", encoding="utf-8") as config:
            config.write(f"\nlisten_addresses = '127.0.0.1'\nport = {port}\nunix_socket_directories = ''\n")
        run(ctl, "-D", data, "-l", path/"postgres.log", "-w", "start")
        options = dict(POSTGRES_HOST="127.0.0.1", POSTGRES_PORT=str(port),
                       POSTGRES_USER=user, POSTGRES_PASSWORD=password)
        previous = {key: os.environ.get(key) for key in options}
        try:
            os.environ.update(options)
            yield
        finally:
            for key, value in previous.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
            run(ctl, "-D", data, "-m", "fast", "-w", "stop")

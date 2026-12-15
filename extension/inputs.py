import socket
from pathlib import Path

from core import Extension, Lines


def file_input(path: Path) -> Extension:
    def read(_: Lines) -> Lines:
        with path.open(encoding="utf-8-sig") as source:
            yield from source

    return read


def socket_input(host: str, port: int) -> Extension:
    def receive(_: Lines) -> Lines:
        with socket.create_server((host, port)) as server:
            print(f"Listening on {host}:{server.getsockname()[1]}", flush=True)
            conn, _addr = server.accept()
            with conn, conn.makefile("r", encoding="utf-8-sig") as source:
                return source.readlines()

    return receive

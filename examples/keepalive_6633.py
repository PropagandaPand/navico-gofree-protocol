#!/usr/bin/env python3
# SPDX-License-Identifier: MIT

"""Open and hold the observed Navico screen-mirror trigger port."""

from __future__ import annotations

import argparse
import socket
import time


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Open and hold a TCP session to the observed GoFree control port."
    )
    parser.add_argument("host", help="device IP or hostname")
    parser.add_argument("--port", type=int, default=6633, help="TCP port")
    parser.add_argument(
        "--connect-timeout",
        type=float,
        default=5.0,
        help="TCP connect timeout in seconds",
    )
    parser.add_argument(
        "--reconnect-delay",
        type=float,
        default=2.0,
        help="delay before reconnecting after disconnect",
    )
    parser.add_argument(
        "--poll-interval",
        type=float,
        default=2.0,
        help="seconds between peer-closed checks",
    )
    return parser.parse_args()


def peer_closed(sock: socket.socket) -> bool:
    try:
        data = sock.recv(1, socket.MSG_PEEK | socket.MSG_DONTWAIT)
    except BlockingIOError:
        return False
    except OSError:
        return True
    return data == b""


def hold_connection(
    host: str,
    port: int,
    connect_timeout: float,
    poll_interval: float,
) -> None:
    with socket.create_connection((host, port), timeout=connect_timeout) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        print(f"connected to {host}:{port}")

        while True:
            if peer_closed(sock):
                raise ConnectionError("peer closed connection")
            time.sleep(poll_interval)


def main() -> int:
    args = parse_args()

    while True:
        try:
            hold_connection(
                host=args.host,
                port=args.port,
                connect_timeout=args.connect_timeout,
                poll_interval=args.poll_interval,
            )
        except KeyboardInterrupt:
            print("\nstopped")
            return 0
        except Exception as exc:
            print(f"disconnected: {exc}")
            time.sleep(args.reconnect_delay)


if __name__ == "__main__":
    raise SystemExit(main())

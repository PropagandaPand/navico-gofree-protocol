#!/usr/bin/env python3
# SPDX-License-Identifier: MIT

"""Listen for Navico GoFree multicast discovery packets."""

from __future__ import annotations

import argparse
import json
import socket
import struct
import time


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Listen for GoFree discovery JSON on 239.2.1.1:2052."
    )
    parser.add_argument("--group", default="239.2.1.1", help="multicast group")
    parser.add_argument("--port", type=int, default=2052, help="UDP port")
    parser.add_argument(
        "--duration",
        type=float,
        default=0.0,
        help="seconds to listen; 0 means forever",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="print compact single-line JSON when possible",
    )
    return parser.parse_args()


def open_socket(group: str, port: int) -> socket.socket:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("", port))

    membership = struct.pack(
        "=4s4s",
        socket.inet_aton(group),
        socket.inet_aton("0.0.0.0"),
    )
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, membership)
    sock.settimeout(1.0)
    return sock


def main() -> int:
    args = parse_args()
    sock = open_socket(args.group, args.port)
    deadline = None if args.duration <= 0 else time.monotonic() + args.duration

    print(f"listening on {args.group}:{args.port}")

    while True:
        if deadline is not None and time.monotonic() >= deadline:
            return 0

        try:
            data, addr = sock.recvfrom(65535)
        except socket.timeout:
            continue

        text = data.decode("utf-8", errors="replace")
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{timestamp}] from {addr[0]}:{addr[1]} ({len(data)} bytes)")

        try:
            payload = json.loads(text)
        except json.JSONDecodeError:
            print(text)
            continue

        if args.compact:
            print(json.dumps(payload, separators=(",", ":"), sort_keys=True))
        else:
            print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())

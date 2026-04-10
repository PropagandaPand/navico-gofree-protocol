#!/usr/bin/env bash
# SPDX-License-Identifier: MIT

set -euo pipefail

HOST="${1:-192.168.76.1}"
PORT="${2:-554}"
PATH_PART="${3:-screenmirror}"

exec ffprobe \
  -hide_banner \
  -loglevel info \
  -rtsp_transport tcp \
  "rtsp://${HOST}:${PORT}/${PATH_PART}"

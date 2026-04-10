# Screen Mirror

## Endpoint

Observed RTSP endpoint:

```text
rtsp://<mfd-ip>:554/screenmirror
```

On the test device, `<mfd-ip>` was `192.168.76.1`.

## Critical Requirement: Port 6633

The screen mirror is not fully independent.

Observed behavior:

- RTSP control requests can succeed without video actually flowing
- media output depends on a live TCP connection to `<mfd-ip>:6633`
- keeping that socket open enables the encoder used by `/screenmirror`

The provided `examples/keepalive_6633.py` is the minimal reference
implementation of that behavior.

## RTSP Transport

TCP transport is strongly recommended:

```bash
ffplay -rtsp_transport tcp rtsp://192.168.76.1:554/screenmirror
```

Why:

- the GoFree Wi-Fi is a direct AP link
- RTP over UDP showed packet loss in testing
- TCP interleaving is more forgiving for third-party clients

## Stream Quirks

Observed issues from the test device:

- missing or inconsistent timestamps
- sparse and irregular IDR frames
- a short corrupt decode phase when attaching mid-GOP
- variable framerate around `15 fps`

Typical symptoms in FFmpeg-based tools:

- `Timestamps are unset in a packet for stream 0`
- `Non-monotonic DTS`
- `RTP: missed N packets`
- short bursts of H.264 decode errors right after connect

## Practical Interop Guidance

If your goal is viewing only:

- keep port `6633` open
- consume RTSP over TCP
- tolerate initial decode errors until the next clean IDR frame

If your goal is rebroadcasting for browsers:

- decode and re-encode the stream
- generate clean timestamps
- force a short GOP
- output browser-friendly H.264

That extra normalization is not specific to the browser. It is mainly a
workaround for the upstream stream's timing and keyframe behavior.

## Quick Probe

With the control port already held open:

```bash
examples/probe_rtsp.sh 192.168.76.1
```

Or directly:

```bash
ffprobe -hide_banner -rtsp_transport tcp rtsp://192.168.76.1:554/screenmirror
```

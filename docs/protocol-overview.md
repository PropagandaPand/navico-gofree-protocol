# Protocol Overview

## Observed Services

The following network services were observed on the test device:

| Function | Transport | Address | Notes |
| --- | --- | --- | --- |
| Service discovery | UDP multicast | `239.2.1.1:2052` | JSON payloads announcing available services |
| Remote/control trigger | TCP | `<mfd-ip>:6633` | Keeping a TCP session open enables screen encoding |
| Screen mirror | RTSP 1.0 / RTP | `rtsp://<mfd-ip>:554/screenmirror` | H.264 video stream |

Observed default GoFree-side device address:

- `192.168.76.1`

That address should be treated as a common default, not as a guaranteed constant.
Prefer discovery or configuration over hard-coding whenever possible.

## Session Flow

Typical third-party client flow:

1. Join the device's GoFree Wi-Fi network.
2. Listen on `239.2.1.1:2052` for JSON service announcements.
3. Open a TCP connection to port `6633` and keep it open.
4. Open `rtsp://<mfd-ip>:554/screenmirror`.
5. Consume the H.264 stream over RTSP/RTP, preferably with TCP transport.

Key interoperability detail:

- The RTSP server may respond to control-plane requests even when no video is
  being emitted.
- In observed behavior, actual media delivery depends on a live TCP session to
  port `6633`.

## Control-Port Behavior

Observed behavior on the test device:

- Port `6633` appears to be part of the vendor remote-control stack.
- Holding a TCP session open on `6633` activates or keeps alive the screen
  encoder used by `/screenmirror`.
- Closing that connection eventually stops media output.

At this stage, simply keeping the socket open is sufficient for interoperability.
No application-level payload has been required for the documented workflow.

## Screen Mirror Characteristics

Observed screen-mirror properties:

| Property | Observed value |
| --- | --- |
| Codec | H.264 Constrained Baseline |
| Resolution | `1280x800` on the test device |
| Framerate | about `15 fps`, variable |
| Audio | none observed |
| GOP / keyframes | infrequent and irregular |
| Timing | timestamps may be missing or inconsistent |

These quirks matter for downstream consumers:

- direct browser delivery is fragile
- HLS muxers often need transcoding because of sparse keyframes
- TCP transport is usually more reliable than UDP on the direct AP link

## Recommended Interop Strategy

For robust third-party viewing or republishing:

1. hold the `6633` socket open for the lifetime of the session
2. pull RTSP over TCP
3. expect a short corrupt phase at startup
4. normalize timestamps and keyframes before browser delivery

## Test Coverage

Confirmed on:

- Simrad NSS12 evo3

Wanted:

- captures and confirmations from additional Navico-family devices

# Navico GoFree Protocol Notes

Reverse-engineered notes, examples, and interoperability helpers for the
Navico GoFree wireless stack used by marine multifunction displays.

This repository focuses on the network-facing protocol behavior only:

- UDP multicast service discovery on `239.2.1.1:2052`
- TCP control/trigger behavior on port `6633`
- RTSP screen mirroring via `/screenmirror`
- Player and tooling interoperability notes for third-party clients

It does not include product-specific deployment details, private infrastructure,
vendor firmware, or proprietary application code.

## Status

Current observations are primarily based on a Simrad NSS12 evo3. The same
service layout may apply to other Navico-family devices, but that should be
treated as an interoperability hypothesis until confirmed with captures.

## Quick Start

Listen for multicast announcements:

```bash
python3 examples/discover_2052.py
```

Hold the control port open:

```bash
python3 examples/keepalive_6633.py 192.168.76.1
```

Probe the RTSP screen mirror:

```bash
examples/probe_rtsp.sh 192.168.76.1
```

## Repository Layout

- `docs/protocol-overview.md` - service map and session flow
- `docs/discovery.md` - multicast discovery behavior on `239.2.1.1:2052`
- `docs/screenmirror.md` - RTSP endpoint, control trigger, and video quirks
- `examples/` - small reference tools for discovery, keepalive, and probing
- `captures/` - sanitized packet captures and notes

## Scope

In scope:

- Observed network endpoints
- Packet formats that can be captured from the wire
- Client behavior required for interoperability
- Reproducible example code

Out of scope:

- Reverse engineering of vendor firmware or mobile apps
- Deployment guides for private servers or field hardware
- Secrets, credentials, or internal infrastructure

## Legal / Interoperability Note

This repository documents observed network behavior for compatibility and
interoperability purposes. It contains only original documentation and example
code. Vendor trademarks such as Navico, Simrad, Lowrance, and B&G belong to
their respective owners.

## Contributing

Useful additions:

- sanitized `pcapng` captures from more device families
- confirmed discovery payload examples
- differences between NSS, NSO, GO, Lowrance, and B&G units
- RTSP or control-port behavior changes across firmware versions

## License

All original content in this repository is provided under the MIT License. See
`LICENSE`.

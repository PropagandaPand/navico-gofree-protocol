# Navico GoFree Screen Mirroring / Streaming Protocol Notes

Reverse-engineered notes, examples, and interoperability helpers for the
Navico GoFree wireless stack used by marine multifunction displays from
**Simrad, Lowrance, and B&G**.

This repository is intended for people searching for topics such as:

- Navico GoFree protocol
- Navico GoFree streaming protocol
- Navico GoFree screen mirroring
- Lowrance screen mirroring protocol
- Simrad screen mirroring protocol
- B&G screen mirroring protocol
- Lowrance / Simrad livestream or video stream
- RTSP screen mirror on Navico-family devices
- reverse engineering of Navico wireless display streaming

This repository focuses on **observed network-facing protocol behavior** only:

- UDP multicast service discovery on `239.2.1.1:2052`
- TCP control / trigger behavior on port `6633`
- RTSP screen mirroring via `/screenmirror`
- player and tooling interoperability notes for third-party clients

It does **not** include product-specific private deployment details, vendor
firmware, proprietary application code, credentials, or internal
infrastructure.

## Status

Current observations are based primarily on a Simrad NSS12 evo3. Parts of the
same screen mirroring / streaming service layout may also be relevant to other
Navico-family devices, including Simrad, Lowrance, and B&G units, where
confirmed by captures or interoperability testing.

## Quick Start

Listen for multicast discovery announcements:

```bash
python3 examples/discover_2052.py
```

Hold the control / trigger port open:

```bash
python3 examples/keepalive_6633.py 192.168.76.1
```

Probe the RTSP screen mirroring / streaming endpoint:

```bash
examples/probe_rtsp.sh 192.168.76.1
```

## Search / Discovery Notes

People often arrive here while looking for:

- why Navico / Simrad / Lowrance screen mirroring does not start
- which port must remain open for GoFree screen streaming
- how `/screenmirror` behaves
- whether Navico GoFree uses RTSP for display mirroring
- how service discovery works on `239.2.1.1:2052`
- how the control connection on port `6633` affects stream startup

These notes document **observed interoperability behavior from the wire** so
third-party clients and tools can interact with compatible devices more
reliably.

## Repository Layout

- `docs/protocol-overview.md` - service map and session flow
- `docs/discovery.md` - multicast discovery behavior on `239.2.1.1:2052`
- `docs/screenmirror.md` - RTSP screen mirroring / streaming endpoint, control trigger, and video quirks
- `examples/` - small reference tools for discovery, keepalive, and probing

## Scope

In scope:

- Observed network behavior and endpoints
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
code intended to help third-party tooling interoperate with compatible devices.
Vendor trademarks such as Navico, Simrad, Lowrance, and B&G belong to their
respective owners.

## Contributing

Useful additions:

- confirmed captures and notes from Lowrance, Simrad, and B&G devices
- firmware-version-specific observations from Navico-family devices
- confirmed discovery payload examples
- differences between NSS, NSO, GO, Lowrance, and B&G units
- RTSP or control-port behavior changes across firmware versions

## Related Search Terms

Navico, GoFree, Simrad, Lowrance, B&G, screen mirroring, screenmirror, RTSP,
marine display streaming, wireless MFD streaming, protocol notes,
interoperability, packet capture, reverse engineering

## License

All original content in this repository is provided under the MIT License. See
`LICENSE`.

# Discovery

## Transport

Observed service discovery uses UDP multicast:

- group: `239.2.1.1`
- port: `2052`
- payload format: JSON

The device periodically emits multicast announcements on its own access-point
network. A client can passively listen and extract the advertised endpoints.

## What Discovery Is Useful For

In captures from the test device, the announcements provided enough information
to locate the major services needed for interoperability:

- RTSP service on port `554`
- control/trigger service on port `6633`
- device metadata and service inventory

Exact field names can vary by device or firmware. If you are documenting a new
unit, preserve example payloads in `captures/` and annotate them here.

## Capture Tips

Passive inspection:

```bash
tcpdump -n -vv -A udp port 2052
```

Reference listener:

```bash
python3 examples/discover_2052.py
```

## Notes

- Multicast reception can depend on interface and OS behavior. On Linux, joining
  the group on `0.0.0.0` is often enough on the active GoFree interface.
- Discovery is useful, but a fallback to a configured device address is still
  practical because many setups use `192.168.76.1`.
- If you record captures for publication, remove unrelated traffic first.

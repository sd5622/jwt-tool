#!/usr/bin/env python3
"""jwt-tool — decode and inspect JWTs (header/payload/exp check). Zero dependencies."""
from __future__ import annotations

import argparse
import base64
import json
import sys
import time


def b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + padding)


def decode(token: str) -> dict:
    parts = token.split(".")
    if len(parts) != 3:
        raise ValueError("not a JWS (needs 3 dot-separated parts)")
    header = json.loads(b64url_decode(parts[0]))
    payload = json.loads(b64url_decode(parts[1]))
    return {"header": header, "payload": payload}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="jwt-tool")
    parser.add_argument("token", help="JWT string")
    args = parser.parse_args(argv)
    try:
        decoded = decode(args.token)
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("header:", json.dumps(decoded["header"], ensure_ascii=False))
    print("payload:", json.dumps(decoded["payload"], ensure_ascii=False))
    exp = decoded["payload"].get("exp")
    if isinstance(exp, (int, float)):
        remaining = exp - time.time()
        verdict = "valid" if remaining > 0 else "EXPIRED"
        print(f"exp: {time.strftime('%Y-%m-%d %H:%M', time.gmtime(exp))} ({verdict}, "
              f"{remaining / 86400:.1f}d left)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

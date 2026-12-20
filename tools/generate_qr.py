#!/usr/bin/env python3
"""Generate QR PNGs from a reviewed routes.json file."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse


def valid_url(value: str) -> bool:
    if not isinstance(value, str) or any(
        x in value.lower() for x in ("tbd", "example.com", "<", ">")
    ):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("routes", type=Path)
    parser.add_argument("--out", type=Path, default=Path("qr-output"))
    args = parser.parse_args()

    try:
        import qrcode
        from qrcode.constants import ERROR_CORRECT_H
    except ImportError as exc:
        raise SystemExit(
            'Missing dependency. Install with: pip install "qrcode[pil]"'
        ) from exc

    routes = json.loads(args.routes.read_text(encoding="utf-8"))
    if not isinstance(routes, dict) or not routes:
        raise SystemExit("routes.json must be a non-empty JSON object of label: HTTPS URL pairs")

    args.out.mkdir(parents=True, exist_ok=True)
    for label, url in routes.items():
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", label):
            raise SystemExit(f"Unsafe route label: {label!r}")
        if not valid_url(url):
            raise SystemExit(f"Refusing unresolved or non-HTTPS URL for {label!r}: {url!r}")
        qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=10, border=4)
        qr.add_data(url)
        qr.make(fit=True)
        image = qr.make_image(fill_color="black", back_color="white")
        image.save(args.out / f"{label}.png")
        print(f"{label}: {url} -> {args.out / (label + '.png')}")


if __name__ == "__main__":
    main()

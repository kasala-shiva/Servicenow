#!/usr/bin/env python3
"""Read records from a ServiceNow Table API endpoint."""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit, urlunsplit
from urllib.request import (
    HTTPRedirectHandler,
    Request,
    build_opener,
)

MAX_LIMIT = 1000
TABLE_NAME_PATTERN = re.compile(r"[A-Za-z0-9_]+\Z")


def normalize_instance_url(value: str) -> str:
    """Validate an HTTPS instance origin and return it without a trailing slash."""
    parsed = urlsplit(value)
    if (
        parsed.scheme.lower() != "https"
        or not parsed.netloc
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("SN_INSTANCE_URL must be an HTTPS instance origin")
    try:
        parsed.port
    except ValueError as error:
        raise ValueError("SN_INSTANCE_URL contains an invalid port") from error

    return urlunsplit(("https", parsed.netloc, "", "", ""))


def build_request(
    instance_url: str,
    username: str,
    password: str,
    table: str,
    limit: int,
    query: str | None = None,
    fields: list[str] | None = None,
) -> Request:
    """Build an authenticated, read-only Table API request."""
    base_url = normalize_instance_url(instance_url)
    if not TABLE_NAME_PATTERN.fullmatch(table):
        raise ValueError("table must contain only letters, digits, or underscores")
    if not 1 <= limit <= MAX_LIMIT:
        raise ValueError(f"limit must be between 1 and {MAX_LIMIT}")
    if fields is not None and (
        not fields or any(not field or "," in field for field in fields)
    ):
        raise ValueError("fields must be a non-empty list of field names")

    params = {"sysparm_limit": str(limit)}
    if query:
        params["sysparm_query"] = query
    if fields:
        params["sysparm_fields"] = ",".join(fields)

    url = f"{base_url}/api/now/table/{table}?{urlencode(params)}"
    credentials = base64.b64encode(f"{username}:{password}".encode()).decode("ascii")
    return Request(
        url,
        headers={
            "Authorization": f"Basic {credentials}",
            "Accept": "application/json",
            "User-Agent": "servicenow-toolkit/0.1",
        },
        method="GET",
    )


def fetch_records(request: Request) -> list[dict[str, object]]:
    """Fetch and decode the API result, raising safe errors for invalid responses."""
    class RejectRedirects(HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, new_url):
            return None

    opener = build_opener(RejectRedirects)
    with opener.open(request, timeout=30) as response:
        payload = json.load(response)

    if not isinstance(payload, dict) or not isinstance(payload.get("result"), list):
        raise ValueError("ServiceNow returned an unexpected response format")
    return payload["result"]


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", required=True, help="ServiceNow table name")
    parser.add_argument(
        "--limit",
        type=int,
        default=100,
        help=f"maximum records to retrieve (1–{MAX_LIMIT}; default: 100)",
    )
    parser.add_argument("--query", help="ServiceNow encoded query")
    parser.add_argument(
        "--fields",
        help="comma-separated field names to retrieve",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    instance_url = os.environ.get("SN_INSTANCE_URL", "")
    username = os.environ.get("SN_USERNAME", "")
    password = os.environ.get("SN_PASSWORD", "")
    if not all((instance_url, username, password)):
        print(
            "Set SN_INSTANCE_URL, SN_USERNAME, and SN_PASSWORD in the environment.",
            file=sys.stderr,
        )
        return 2

    fields = args.fields.split(",") if args.fields is not None else None
    try:
        request = build_request(
            instance_url,
            username,
            password,
            args.table,
            args.limit,
            args.query,
            fields,
        )
        records = fetch_records(request)
    except HTTPError as error:
        print(f"ServiceNow returned HTTP {error.code}.", file=sys.stderr)
        return 1
    except (URLError, TimeoutError):
        print("Could not connect to the ServiceNow instance.", file=sys.stderr)
        return 1
    except (UnicodeEncodeError, ValueError, json.JSONDecodeError) as error:
        print(f"Request failed: {error}", file=sys.stderr)
        return 2

    json.dump(records, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

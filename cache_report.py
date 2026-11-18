"""Read cache usage from saved Hostlinku JSON response bodies."""

import argparse
import json
import sys
from pathlib import Path


def token_count(*values: object) -> int | None:
    for value in values:
        if type(value) is int and value >= 0:
            return value
    return None


def as_object(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def cache_report(response: dict) -> tuple[str, int | None, int | None]:
    usage = as_object(response.get("usage"))
    response_type = response.get("object")
    read = usage.get("cache_read_input_tokens")
    write = usage.get("cache_creation_input_tokens")

    if response_type == "response" or "input_tokens_details" in usage:
        endpoint = "/v1/responses"
        details = as_object(usage.get("input_tokens_details"))
    elif response_type == "chat.completion" or "prompt_tokens" in usage or "prompt_tokens_details" in usage:
        endpoint = "/v1/chat/completions"
        details = as_object(usage.get("prompt_tokens_details"))
    elif response.get("type") == "message" or "input_tokens" in usage or read is not None or write is not None:
        endpoint = "/v1/messages"
        details = {}
    else:
        endpoint = "unknown"
        details = {}

    return (
        endpoint,
        token_count(details.get("cached_tokens"), read),
        token_count(details.get("cache_write_tokens"), details.get("cache_creation_tokens"), write),
    )


def status(count: int | None) -> str:
    if count is None:
        return "not reported"
    if count == 0:
        return "zero reported"
    return "hit reported"


def display(count: int | None) -> str:
    return "n/a" if count is None else str(count)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", nargs="+", type=Path, help="saved non-streaming JSON response files")
    args = parser.parse_args()
    result = 0
    for path in args.responses:
        try:
            response = json.loads(path.read_text(encoding="utf-8-sig"))
            if not isinstance(response, dict) or "error" in response:
                raise ValueError("expected a successful API response object")
        except (OSError, ValueError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            result = 1
            continue
        endpoint, read, write = cache_report(response)
        print(f"{path}: {endpoint} | read={display(read)} ({status(read)}) | write={display(write)}")
    return result


if __name__ == "__main__":
    raise SystemExit(main())

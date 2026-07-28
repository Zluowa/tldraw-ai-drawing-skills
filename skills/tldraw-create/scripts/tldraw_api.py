#!/usr/bin/env python3
"""Small authenticated client for the local tldraw Offline Canvas API."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


DEFAULT_SERVER = Path.home() / "Library/Application Support/tldraw/server.json"


class CanvasApi:
    def __init__(self, server_path: Path) -> None:
        info = json.loads(server_path.read_text(encoding="utf-8"))
        self.base = f"http://127.0.0.1:{int(info['port'])}"
        self.token = str(info["token"])

    def request(self, method: str, path: str, payload=None):
        data = None
        headers = {"Authorization": f"Bearer {self.token}"}
        if payload is not None:
            data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            headers["Content-Type"] = "application/json"
        elif method == "POST":
            data = b""
        request = urllib.request.Request(
            self.base + path, data=data, headers=headers, method=method
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Canvas API HTTP {exc.code}: {body}") from exc

    def docs(self):
        result = self.request(
            "POST",
            "/api/search",
            {"code": "return await api.getDocs({})"},
        )
        return result.get("result", [])

    def resolve(self, doc_id: str | None, name: str | None):
        if doc_id:
            return {"id": doc_id}
        docs = self.docs()
        if name:
            needle = name.casefold()
            docs = [
                doc
                for doc in docs
                if needle in str(doc.get("name", "")).casefold()
                or needle in str(doc.get("filePath", "")).casefold()
            ]
        if not docs:
            raise RuntimeError("No matching open tldraw document")
        return max(docs, key=lambda doc: int(doc.get("lastActive") or 0))

    @staticmethod
    def encoded(doc_id: str) -> str:
        return urllib.parse.quote(doc_id, safe=":")


def print_json(value) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def add_target(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--doc", help="Exact Canvas API document id")
    parser.add_argument("--name", help="Substring of visible title or file path")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--server", type=Path, default=DEFAULT_SERVER)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List open tldraw documents")
    for command in ("workspace", "status"):
        child = sub.add_parser(command)
        add_target(child)
    execute = sub.add_parser("exec")
    add_target(execute)
    source = execute.add_mutually_exclusive_group(required=True)
    source.add_argument("--code")
    source.add_argument("--code-file", type=Path)

    args = parser.parse_args()
    try:
        api = CanvasApi(args.server)
        if args.command == "list":
            print_json(api.docs())
            return 0

        document = api.resolve(args.doc, args.name)
        doc_id = str(document["id"])
        base = f"/api/doc/{api.encoded(doc_id)}"
        if args.command == "workspace":
            response = api.request("POST", base + "/script-workspace")
        elif args.command == "status":
            response = api.request("GET", base + "/script-status")
        else:
            code = (
                args.code_file.read_text(encoding="utf-8")
                if args.code_file
                else args.code
            )
            response = api.request("POST", base + "/exec", {"code": code})
        print_json({"document": document, "response": response})
        return 0
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

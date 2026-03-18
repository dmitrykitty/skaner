from __future__ import annotations

import sys

from scanner import Scanner, TokenKind


def _format_value(value: object | None) -> str:
    if value is None:
        return ""
    return str(value)


def main() -> int:
    # Reads the whole stdin; task assumes a single expression line, but this also works
    # if the input contains embedded newlines (columns will reset at \n).
    source = sys.stdin.read()
    # Don't strip left side: leading whitespace affects columns only until skipped.
    source = source.rstrip("\n")

    scanner = Scanner(source)

    while True:
        tok = scanner.next_token()

        # Required output: pairs (code, value)
        print(f"({tok.kind}, {_format_value(tok.value)})")

        if tok.kind == TokenKind.ERROR:
            # Localization: column number where the bad token starts.
            print(
                f"# lexical error at column {tok.column}: unexpected character {tok.value!r}",
                file=sys.stderr,
            )

        if tok.kind == TokenKind.EOF:
            break

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

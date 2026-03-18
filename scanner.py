from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


class TokenKind:
    INT = "INT"
    IDENT = "IDENT"

    PLUS = "PLUS"
    MINUS = "MINUS"
    STAR = "STAR"
    SLASH = "SLASH"

    LPAREN = "LPAREN"
    RPAREN = "RPAREN"

    EOF = "EOF"
    ERROR = "ERROR"


_SINGLE_CHAR_TOKENS: dict[str, str] = {
    "+": TokenKind.PLUS,
    "-": TokenKind.MINUS,
    "*": TokenKind.STAR,
    "/": TokenKind.SLASH,
    "(": TokenKind.LPAREN,
    ")": TokenKind.RPAREN,
}


@dataclass(frozen=True)
class Token:
    kind: str
    value: Optional[object]
    column: int  # 1-based column where this token starts


class Scanner:
    """A tiny hand-written scanner for arithmetic expressions.

    Error handling strategy:
    - When an unexpected character is encountered, the scanner returns an ERROR token.
    - The scanner always consumes at least one character on error, so the caller
      can keep scanning and we avoid infinite loops.
    - The token carries the starting column; `main.py` may report it to the user.

    Supported tokens:
    - INT: sequence of digits (unsigned integer)
    - IDENT: letter followed by letters/digits
    - + - * / ( )
    - EOF
    """

    def __init__(self, source: str):
        self._src = source
        self._i = 0
        self._column = 1

    def _peek(self) -> str:
        if self._i >= len(self._src):
            return ""
        return self._src[self._i]

    def _advance(self) -> str:
        if self._i >= len(self._src):
            return ""
        ch = self._src[self._i]
        self._i += 1

        if ch == "\n":
            self._column = 1
        else:
            self._column += 1
        return ch

    def _skip_whitespace(self) -> None:
        # First stage of scanning: ignore spaces and other whitespace between tokens.
        while True:
            ch = self._peek()
            if ch and ch.isspace():
                self._advance()
                continue
            return

    def next_token(self) -> Token:
        self._skip_whitespace()

        start_col = self._column
        ch = self._peek()

        if ch == "":
            return Token(TokenKind.EOF, None, start_col)

        if ch.isdigit():
            digits: list[str] = []
            while True:
                ch2 = self._peek()
                if not ch2.isdigit():
                    break
                digits.append(self._advance())
            text = "".join(digits)
            return Token(TokenKind.INT, int(text), start_col)

        if ch.isalpha():
            chars: list[str] = []
            while True:
                ch2 = self._peek()
                if not (ch2.isalpha() or ch2.isdigit()):
                    break
                chars.append(self._advance())
            text = "".join(chars)
            return Token(TokenKind.IDENT, text, start_col)

        if ch in _SINGLE_CHAR_TOKENS:
            kind = _SINGLE_CHAR_TOKENS[ch]
            self._advance()
            return Token(kind, ch, start_col)

        # Unknown character => lexical error.
        bad = self._advance()
        return Token(TokenKind.ERROR, bad, start_col)

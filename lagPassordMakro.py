#!/usr/bin/env python3
import getpass
import sys


# Oversettelse fra tegn til norske RMK-tastekoder (Fedora / "Norsk")
# Format: tegn -> liste med (operasjon, keycode)
def tap(kc):
    return [("tap", kc)]


def mod(m, kc):
    return [("down", m), ("tap", kc), ("up", m)]


def dead(m, kc):
    return [("down", m), ("tap", kc), ("up", m), ("tap", "Space")]


CHAR_MAP = {
    # Norske bokstaver
    "æ": tap("Quote"),
    "Æ": mod("LShift", "Quote"),
    "ø": tap("Semicolon"),
    "Ø": mod("LShift", "Semicolon"),
    "å": tap("LeftBracket"),
    "Å": mod("LShift", "LeftBracket"),
    # Direkte symboler
    "+": tap("Minus"),
    "-": tap("Slash"),
    "\\": tap("Equal"),
    "'": tap("Backslash"),
    "|": tap("Grave"),
    "<": tap("NonusBackslash"),
    ",": tap("Comma"),
    ".": tap("Dot"),
    # Shift-symboler
    "!": mod("LShift", "Kc1"),
    '"': mod("LShift", "Kc2"),
    "#": mod("LShift", "Kc3"),
    "¤": mod("LShift", "Kc4"),
    "%": mod("LShift", "Kc5"),
    "&": mod("LShift", "Kc6"),
    "/": mod("LShift", "Kc7"),
    "(": mod("LShift", "Kc8"),
    ")": mod("LShift", "Kc9"),
    "=": mod("LShift", "Kc0"),
    "?": mod("LShift", "Minus"),
    "*": mod("LShift", "Backslash"),
    ">": mod("LShift", "NonusBackslash"),
    ";": mod("LShift", "Comma"),
    ":": mod("LShift", "Dot"),
    "_": mod("LShift", "Slash"),
    "§": mod("LShift", "Grave"),
    # AltGr-symboler (RAlt)
    "@": mod("RAlt", "Kc2"),
    "£": mod("RAlt", "Kc3"),
    "$": mod("RAlt", "Kc4"),
    "€": mod("RAlt", "Kc5"),
    "{": mod("RAlt", "Kc7"),
    "[": mod("RAlt", "Kc8"),
    "]": mod("RAlt", "Kc9"),
    "}": mod("RAlt", "Kc0"),
    # Døde taster gjort levende (+ Space)
    "`": dead("LShift", "Equal"),
    "^": dead("LShift", "RightBracket"),
    "~": dead("RAlt", "RightBracket"),
}


def to_operations(secret: str, add_enter: bool) -> list[str]:
    ops = []
    i = 0
    while i < len(secret):
        ch = secret[i]
        # Kun ASCII bokstaver, tall og mellomrom er identiske på US og norsk oppsett
        if ch.isascii() and (ch.isalnum() or ch == " "):
            j = i + 1
            while (
                j < len(secret)
                and secret[j].isascii()
                and (secret[j].isalnum() or secret[j] == " ")
            ):
                j += 1
            ops.append(f'{{ operation = "text", text = "{secret[i:j]}" }}')
            i = j
        elif ch in CHAR_MAP:
            for op, kc in CHAR_MAP[ch]:
                ops.append(f'{{ operation = "{op}", keycode = "{kc}" }}')
            i += 1
        else:
            sys.exit(f"Tegn ikke støttet i tabellen: {ch!r}")

    if add_enter:
        ops.append('{ operation = "tap", keycode = "Enter" }')
    return ops


def main():
    args = sys.argv[1:]
    add_enter = True
    if "--no-enter" in args:
        add_enter = False
        args.remove("--no-enter")

    if len(args) > 1:
        sys.exit("Bruk: ./lag_makro.py [--no-enter] ['passord']")

    secret = args[0] if args else getpass.getpass("Lim inn tekst/passord (skjult): ")
    ops = to_operations(secret, add_enter)

    print("[[behavior.macro.macros]]")
    print("operations = [")
    for op in ops:
        print(f"    {op},")
    print("]")


if __name__ == "__main__":
    main()

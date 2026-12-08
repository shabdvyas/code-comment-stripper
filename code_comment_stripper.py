#!/usr/bin/env python3
"""Code Comment Stripper - remove comments from source code files.

Supports Python (# and triple-quoted docstrings), JavaScript/TypeScript,
C, C++, Java (// and /* */), and HTML (<!-- -->).
Keeps string literals intact so '#' or '//' inside quotes is preserved.
Usage:
    python3 code_comment_stripper.py app.py
    python3 code_comment_stripper.py app.js --language js --write
Run with no arguments for a built-in demo.
"""

import argparse
import re
import sys


def strip_python(source, remove_docstrings=False):
    """Strip # comments (and optionally docstrings) from Python source."""
    out_lines = []
    for line in source.splitlines():
        result = []
        i = 0
        in_str = None
        while i < len(line):
            ch = line[i]
            if in_str:
                result.append(ch)
                if ch == "\\":
                    if i + 1 < len(line):
                        result.append(line[i + 1])
                        i += 2
                        continue
                elif ch == in_str:
                    in_str = None
            else:
                if ch in ("'", '"'):
                    in_str = ch
                    result.append(ch)
                elif ch == "#":
                    break
                else:
                    result.append(ch)
            i += 1
        out_lines.append("".join(result).rstrip())
    text = "\n".join(out_lines)
    if remove_docstrings:
        text = re.sub(r'"""[\s\S]*?"""', '""', text)
        text = re.sub(r"'''[\s\S]*?'''", "''", text)
    return text


def strip_c_style(source):
    """Strip // and /* */ comments from C-like languages, keeping strings."""
    out = []
    i, n = 0, len(source)
    in_str = None
    while i < n:
        ch = source[i]
        if in_str:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(source[i + 1])
                i += 2
                continue
            if ch == in_str:
                in_str = None
            i += 1
        elif ch in ('"', "'", "`"):
            in_str = ch
            out.append(ch)
            i += 1
        elif source.startswith("//", i):
            while i < n and source[i] != "\n":
                i += 1
        elif source.startswith("/*", i):
            end = source.find("*/", i + 2)
            i = n if end == -1 else end + 2
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def strip_html(source):
    return re.sub(r"<!--[\s\S]*?-->", "", source)


STRIPPERS = {
    "py": lambda s: strip_python(s),
    "python": lambda s: strip_python(s),
    "js": strip_c_style,
    "ts": strip_c_style,
    "c": strip_c_style,
    "cpp": strip_c_style,
    "java": strip_c_style,
    "html": strip_html,
}

EXT_TO_LANG = {".py": "py", ".js": "js", ".ts": "ts", ".c": "c",
               ".cpp": "cpp", ".java": "java", ".html": "html"}


def strip_source(source, language):
    fn = STRIPPERS.get(language)
    if fn is None:
        raise ValueError(f"Unsupported language: {language}")
    return fn(source)


def demo():
    print("Code Comment Stripper - Demo")
    print("=" * 40)
    py_sample = '''# top comment
name = "Shabd # not a comment"  # trailing comment
print(name)  # say hello
'''
    js_sample = '''// greeting
const url = "https://example.com"; /* inline note */
console.log(url); // done
'''
    print("Python input:\n" + py_sample)
    print("Python output:\n" + strip_python(py_sample))
    print("JS input:\n" + js_sample)
    print("JS output:\n" + strip_c_style(js_sample))


def main():
    parser = argparse.ArgumentParser(description="Remove comments from source code files.")
    parser.add_argument("path", nargs="?", help="Source file to clean")
    parser.add_argument("--language", "-l", default=None,
                        help="Language: py, js, ts, c, cpp, java, html (auto-detected from extension)")
    parser.add_argument("--write", "-w", action="store_true",
                        help="Overwrite the file instead of printing to stdout")
    args = parser.parse_args()

    if not args.path:
        demo()
        return
    try:
        with open(args.path, encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {args.path}")
        raise SystemExit(1)
    language = args.language
    if not language:
        import os
        language = EXT_TO_LANG.get(os.path.splitext(args.path)[1].lower())
        if not language:
            print("Error: cannot detect language - pass --language explicitly.")
            raise SystemExit(1)
    try:
        cleaned = strip_source(source, language)
    except ValueError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)
    removed = len(source.splitlines()) - len([l for l in cleaned.splitlines() if l.strip()])
    if args.write:
        with open(args.path, "w", encoding="utf-8") as f:
            f.write(cleaned)
        print(f"Done: cleaned {args.path} (removed ~{removed} comment-only line(s))")
    else:
        print(cleaned)
        print(f"\n# Removed ~{removed} comment-only line(s)", file=sys.stderr)


if __name__ == "__main__":
    main()

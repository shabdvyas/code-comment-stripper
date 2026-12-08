# Code Comment Stripper

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Remove comments from Python, JavaScript, C, Java and HTML files while keeping string literals intact.

## Features

- Python # comments and C-style // and /* */ comments
- HTML <!-- --> comments
- Strings containing '#' or '//' are preserved
- Print to stdout or rewrite the file with --write

## How to Run

```bash
python3 code_comment_stripper.py
```

Or with arguments:

```bash
python3 code_comment_stripper.py app.py
```

No extra packages needed - Python standard library only.

## Example Output

```
name = "Shabd # not a comment"
print(name)
```

## Author

**Shabd Vyas** - Junior AI Engineer

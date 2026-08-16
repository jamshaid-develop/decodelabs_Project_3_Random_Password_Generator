# Project 3 — Random Password Generator

**DecodeLabs | Python Programming | Batch 2026**

## Project Goal
Generate a random, complex password from a user-selected length using Python's built-in libraries.

## Security-Oriented Implementation
The project material introduces password generation through Python's standard libraries and string manipulation. The image-based guidance used during development specifically emphasized `secrets.choice()` instead of `random.choice()` for secure password generation.

The implementation therefore uses:
- `secrets.choice()` for secure random selection
- `string.ascii_letters`
- `string.digits`
- `string.punctuation`
- a list for collecting generated characters
- `"".join(...)` for efficient final string construction

## Length Validation
The implementation accepts password lengths from **15 through 64 characters**, based on the NIST-oriented guidance shown in the project material reviewed during development.

## Features
- Secure random character selection
- Uppercase and lowercase letters
- Digits
- Punctuation/special characters
- Length validation
- Invalid-input handling
- Menu-based repeated generation
- Explicit Exit option
- No third-party package required

## Python Version
Python 3.12 is fully suitable. The `secrets` module is part of Python's standard library; do **not** install a third-party package named `secrets`.

## How to Run
```bash
python password_generator.py
```

## Example
```text
========== PASSWORD GENERATOR ==========
1. Generate Password
2. Exit
Enter your choice (1/2): 1
Enter the desired password length (15-64): 16

Generated Password: x8@Qm2!...
```

## Testing
- `abc` → invalid number
- `10` → below minimum
- `15` → valid
- `64` → valid
- `65` → above maximum
- generate more than one password
- exit using option 2

## Screenshot
Add the final console-output screenshot to `screenshots/`.

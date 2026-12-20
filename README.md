# fast-hash-verifier

> Lightweight Python CLI utility (40c3bc) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/lenacruz-oss26/fast-hash-verifier.git
cd fast-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "beacon; echo; cache"
hash-verifier --verbose
```

## Highlights

- Build `0.2.3` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 lenacruz-oss26.

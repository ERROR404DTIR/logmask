# logmask

<p align="center"><img src="assets/banner.svg" width="100%" alt="logmask animated workflow"></p>

**Remove sensitive values from application logs before sharing bug reports or support bundles.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Features
- Redacts email addresses, IPv4 addresses, bearer values, JWT-like strings, GitHub tokens and AWS access-key IDs.
- Reads files or standard input and writes to a file or standard output.
- Accepts additional named regular-expression rules from a JSON file.
- Preserves timestamps, log levels and surrounding text.

## Run
Python 3.10+; no package installation is required.

```bash
python3 main.py --help
python3 main.py server.log -o server-redacted.log
cat app.log | python3 main.py -
python3 main.py app.log --rules custom-rules.json -o clean.log
```

## Verify
```bash
python3 main.py --self-test
```

The self-test uses synthetic values and does not modify personal files.

## Project layout
- `main.py` — application and built-in self-test.
- `assets/banner.svg` — animated workflow graphic.
- `LICENSE` — MIT License.

## Contributing
Open an issue with a minimal reproducible example. Keep pull requests focused and run the self-test before submitting.

## License
MIT. See [LICENSE](LICENSE).

---
More open-source work: [error404dt.ir](https://error404dt.ir).

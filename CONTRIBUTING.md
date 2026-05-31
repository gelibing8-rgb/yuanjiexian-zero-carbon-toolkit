# Contributing

Issues and pull requests are welcome.

## Scope

Good contributions include:

- safer parsing for structured drafts;
- better Chinese content formatting;
- status-file validation;
- export templates for publishing platforms;
- tests and documentation.

Please do not submit private credentials, cookies, unpublished client materials, or platform-specific secrets.

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

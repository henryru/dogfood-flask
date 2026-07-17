# dogfood-flask

Intentionally vulnerable Flask app for exercising Deptex's Aegis task agent on
a Python / pip project. Do not deploy.

- Pinned-vulnerable deps in `requirements.txt` (Flask/Werkzeug/Jinja2/PyYAML/requests old CVE'd versions).
- `os`/`subprocess` command injection in `/ping`.
- Unsafe `yaml.load` in `/load`.

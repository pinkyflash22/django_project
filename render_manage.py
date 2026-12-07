"""Run a Django management command against Render using private local credentials."""
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python render_manage.py <command> [arguments]')

    credentials_path = root / 'render-db.local.json'
    if not credentials_path.is_file():
        raise SystemExit('Missing render-db.local.json. Keep this credentials file local; do not upload it.')
    try:
        credentials = json.loads(credentials_path.read_text(encoding='utf-8'))
    except (ValueError, OSError):
        raise SystemExit('Unable to read render-db.local.json as JSON.') from None
    required = ('DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD')
    if any(not isinstance(credentials.get(key), str) or not credentials[key] for key in required):
        raise SystemExit('Local database configuration must contain nonempty strings for all DB_* fields.')

    environment = os.environ.copy()
    environment.update({key: credentials[key] for key in required})
    environment['PGSSLMODE'] = 'require'
    environment['DJANGO_SETTINGS_MODULE'] = 'student_information_system.settings'
    print('Target: Render PostgreSQL (live database), TLS required.', flush=True)
    result = subprocess.run(
        [sys.executable, str(root / 'student_information_system' / 'manage.py'), *sys.argv[1:]],
        cwd=root,
        env=environment,
    )
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()

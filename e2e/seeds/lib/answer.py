"""What a seed's command prints: one JSON object as the last line of stdout, which Lingtai reads.

`run:` answers {"made": true, "message"}, `taken-if:` answers {"taken": true|false, "message"}, and either answers
{"is_error": true, "message"} when it could not do what it was asked. The exit code says nothing about the data.

A seed's script calls `answer("run" | "taken-if", body)`. `body` reads its params with `param()`, works through
Django's ORM, and returns the message. A `taken-if:` body raises `NotThere` when it looked and the data is absent;
`Refused` is `is_error` with its own message (a parent missing, a status no copy has), and anything else raised
(the database will not open, a model will not import) is `is_error` naming the exception's type,
because a check that could not look must never answer "not there" and so make the data a second time.
"""

import contextlib
import json
import os
import sys

# e2e/seeds/lib/ -> the application's root, where manage.py is.
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))


class NotThere(Exception):
    """A check that looked and found the data absent: the only failure that is `taken: false`."""


class Refused(Exception):
    """What the seed was asked cannot be done (a parent missing, a param no row can have): `is_error`, said as is."""


def param(name, required=True):
    """The param `name`, which Lingtai sets as an environment variable of its own name. Empty is not given."""
    value = os.environ.get(name, '').strip()
    if required and not value:
        raise Refused(f'the param {name} is not set')
    return value


def _setup():
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'locallibrary.settings')
    import django
    django.setup()


def answer(command, body):
    """Run `body` with Django set up and print the one line `command` answers, flushed, with nothing after it."""
    try:
        # Whatever Django or the body prints goes to stderr, so the answer is the last line of stdout.
        with contextlib.redirect_stdout(sys.stderr):
            _setup()
            message = body()
        line = {'made': True, 'message': message} if command == 'run' else {'taken': True, 'message': message}
    except NotThere as e:
        line = {'taken': False, 'message': str(e)} if command == 'taken-if' else {'is_error': True, 'message': str(e)}
    except Refused as e:
        line = {'is_error': True, 'message': str(e)}
    except BaseException as e:  # noqa: BLE001 - every other failure is an answer too, never a traceback alone
        line = {'is_error': True, 'message': f'{type(e).__name__}: {e}'}
    sys.stderr.flush()
    sys.stdout.write(json.dumps(line) + '\n')
    sys.stdout.flush()
    os._exit(1 if line.get('is_error') else 0)

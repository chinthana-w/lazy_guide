# lazy_guide

Code snippets for the "Lazy guys guide to web services" article series.

This repository contains one FastAPI application (`application.py`), pinned Python dependencies (`requirements.txt`), and a process file (`Procfile`) that starts that application with gunicorn.

## Purpose

`application.py` builds a FastAPI app and registers two routes:

- `GET /` returns the string `Home page`.
- `POST /api/v1/echo/` reads the raw request body and returns that body.

The app is created with `debug=True`. CORS middleware is added with `allow_origins=['*']`, `allow_credentials=True`, `allow_methods=['*']`, and `allow_headers=['*']`.

The series name comes from the original README. Article text and article URLs are not in this repository.

## Layout

| Path | Contents |
| --- | --- |
| `application.py` | FastAPI app, the two routes above, and a `python application.py` entry point. |
| `requirements.txt` | Exact versions for the Python packages listed under Requirements. |
| `Procfile` | A `web` process: `gunicorn application:app -w 1 -k uvicorn.workers.UvicornWorker`. |
| `.gitignore` | Ignore rules for Python bytecode, virtualenvs, packaging output, test and type-checker caches, and `.elasticbeanstalk/*` (with exceptions for `*.cfg.yml` and `*.global.yml`). |
| `README.md` | This file. |

## Requirements

No Python version is recorded in this repository. Install the packages pinned in `requirements.txt`:

```bash
pip install -r requirements.txt
```

`application.py` imports `fastapi` and `uvicorn`. The Procfile runs `gunicorn` and `uvicorn.workers.UvicornWorker`. Versions:

- `fastapi==0.68.0`
- `uvicorn==0.15.0`
- `gunicorn==20.1.0`

These pins are also in `requirements.txt` and are not imported in `application.py` or named in the Procfile:

- `boto3==1.18.6`
- `botocore==1.21.6`
- `requests==2.26.0`
- `uvloop==0.16.0`
- `websocket-client==0.59.0`
- `websockets==9.1`
- `wsproto==1.0.0`

The repository does not say what those extra packages are for.

## How to run

From the repository root, with the requirements installed:

```bash
python application.py
```

That executes `uvicorn.run("application:app")`. The call passes the app import string only. It does not set host, port, reload, or any other option.

The Procfile command, which can also be run directly:

```bash
gunicorn application:app -w 1 -k uvicorn.workers.UvicornWorker
```

That command sets one worker and the Uvicorn worker class. It does not set a bind address.

## Status and limitations

- The only application code is the two routes in `application.py`. `debug=True` is set on the FastAPI instance.
- CORS allows every origin, method, and header, and credentials are enabled.
- `requirements.txt` pins the versions listed above. The repository does not name a Python version, and it does not say that these pins track newer releases.
- There are no tests in this repository, and there are no CI workflow files.
- No Elastic Beanstalk application files are committed. `.gitignore` ignores `.elasticbeanstalk/*`, except `*.cfg.yml` and `*.global.yml`.

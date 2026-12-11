"""FastAPI sample for the Lazy guys guide to web services series.

GET / returns the string 'Home page'.
POST /api/v1/echo/ reads the raw request body and returns it.

Running this file calls uvicorn.run("application:app"). The Procfile starts
the same app with gunicorn and one Uvicorn worker.
"""

import uvicorn
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

# Constructed with debug=True.
app = FastAPI(debug=True)

# Any origin, method, and header, with credentials allowed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/')
async def root():
  """Return the string 'Home page'."""
  return 'Home page'

@app.post("/api/v1/echo/")
async def echo(request: Request):
    """Read the raw request body and return it as the response body."""
    body = await request.body()
    return Response(body)

if __name__ == "__main__":
  # Host, port, and other uvicorn options are left unset.
  uvicorn.run("application:app")

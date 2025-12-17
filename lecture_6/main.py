"""
A really powerful and full-featured FastAPI app
for self-confident and healthy people.
"""

from fastapi import FastAPI

app = FastAPI(
    title="Healthchecker",
    description="Get a false hope using this API",
    version="0.1.0",
)


@app.get("/healthcheck")
async def healthcheck() -> dict:
    """
    Give hope to anyone who visits this page.

    :return: Hope.
    :rtype: dict
    """
    return {"status": "ok"}

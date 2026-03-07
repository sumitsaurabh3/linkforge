from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse
from fastapi import HTTPException
from . import models, schemas
from .database import get_db
from .utils import encode_base62
from .cache import redis_client
from datetime import datetime
from fastapi import Request
from .rate_limiter import rate_limit

router = APIRouter()

@router.post("/shorten")
async def create_short_url(
    request: Request,
    url_request: schemas.URLRequest,
    db: Session = Depends(get_db)
):

    await rate_limit(request)

    # Check if URL already exists
    existing_url = db.query(models.URL).filter(
        models.URL.original_url == url_request.url
    ).first()

    if existing_url:
        return {
            "short_url": f"http://localhost:8000/{existing_url.short_code}"
        }

    new_url = models.URL(
        original_url=url_request.url,
        expires_at=url_request.expires_at
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    short_code = encode_base62(new_url.id)

    new_url.short_code = short_code
    db.commit()

    return {
        "short_url": f"http://localhost:8000/{short_code}"
    }
@router.get("/analytics/{short_code}")
def get_analytics(short_code: str, db: Session = Depends(get_db)):

    url = db.query(models.URL).filter(models.URL.short_code == short_code).first()

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    return {
        "short_code": url.short_code,
        "original_url": url.original_url,
        "clicks": url.clicks
    }

@router.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):

    cached_url = redis_client.get(short_code)

    if cached_url:

        # still update click count in database
        url = db.query(models.URL).filter(
            models.URL.short_code == short_code
        ).first()

        if url:
            url.clicks += 1
            db.commit()

        return RedirectResponse(url=cached_url, status_code=302)

    url = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    # store in redis
    redis_client.set(short_code, url.original_url)

    # increase click count
    url.clicks += 1
    db.commit()

    return RedirectResponse(url=url.original_url, status_code=302)
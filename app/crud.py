from sqlalchemy.orm import Session
from app import models
from app.utils import generate_short_code


def create_short_url(db: Session, original_url: str):

    existing = (
        db.query(models.URL)
        .filter(models.URL.original_url == str(original_url))
        .first()
    )

    if existing:
        return existing

    while True:
        short_code = generate_short_code()

        code_exists = (
            db.query(models.URL)
            .filter(models.URL.short_code == short_code)
            .first()
        )

        if not code_exists:
            break

    url = models.URL(
        original_url=str(original_url),
        short_code=short_code
    )

    db.add(url)
    db.commit()
    db.refresh(url)

    return url


def get_original_url(db: Session, short_code: str):
    return (
        db.query(models.URL)
        .filter(models.URL.short_code == short_code)
        .first()
    )
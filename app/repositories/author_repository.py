from typing import Protocol

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.author import Author
from app.schemas.author import AuthorCreate


class AuthorRepositoryProtocol(Protocol):
    def get_all_authors(self) -> list[Author]:
        ...

    def create_author(self, author_data: AuthorCreate) -> Author:
        ...


class AuthorRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_authors(self) -> list[Author]:
        statement = select(Author)
        result = self.db.execute(statement)

        return list(result.scalars().all())

    def create_author(self, author_data: AuthorCreate) -> Author:
        author = Author(
            name=author_data.name,
            country=author_data.country,
        )

        self.db.add(author)
        self.db.commit()
        self.db.refresh(author)

        return author
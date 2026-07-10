from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
from app.models.book import Book


class Author(Base):
    __tablename__ = "authors"
    id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement = True
    )
    name:Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    country:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    books:Mapped[list["Book"]] = relationship(
        back_populates="author",
        cascade = "all,delete-orphan"
    )


from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped,DeclarativeBase,mapped_column,relationship
from app.database import Base
from app.models.author import Author

class Book(Base):
    __tablename__ = "books"
    id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    title:Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    year:Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    author_id : Mapped[int] = mapped_column(
        ForeignKey("authors.id",ondelete="CASCADE"),
        nullable=False
    )
    authors: Mapped["Author"] = relationship(
        back_populates="books"
    )
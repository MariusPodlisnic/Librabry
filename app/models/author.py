from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped,DeclarativeBase,mapped_column,relationship



class Base (DeclarativeBase):
    pass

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
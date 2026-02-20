Relationship in sqlalchemy 2.0


from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey

In this, rentals: and movie: are the values that is used in back_populates. The name can be any but it should be used correctly in back_populates.

Since rentals will be many for a movie, the list["Rental"] is mentioned.

class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    rentals: Mapped[list["Rental"]] = relationship(back_populates="movie")

class Rental(Base):
    __tablename__ = "rentals"

    id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"))
    movie: Mapped["Movie"] = relationship(back_populates="rentals")

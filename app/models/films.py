from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class FilmORM(Base):
    __tablename__ = "films"

    film_name: Mapped[str] = mapped_column(String(255), unique=True)
    category: Mapped[str] = mapped_column()
    watched: Mapped[bool] = mapped_column(default=False)

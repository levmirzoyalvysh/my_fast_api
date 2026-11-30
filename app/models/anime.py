from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class AnimeORM(Base):
    __tablename__="anime"

    anime_name: Mapped[str] = mapped_column(String(255))
    anime_category: Mapped[str] = mapped_column()
    watched: Mapped[bool] = mapped_column(default=False)
    


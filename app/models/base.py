
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase

from uuid import uuid4 , UUID

class Base(DeclarativeBase):

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

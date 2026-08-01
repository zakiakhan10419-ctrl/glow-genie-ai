"""ChatSession ORM model — one consultation conversation."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, CreatedAtMixin, UpdatedAtMixin


class ChatSession(CreatedAtMixin, UpdatedAtMixin, Base):
    __tablename__ = "chat_sessions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    session_id: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False, index=True
    )
    customer_name: Mapped[str | None] = mapped_column(String(150))
    customer_phone: Mapped[str | None] = mapped_column(String(30))
    customer_language: Mapped[str] = mapped_column(
        String(30), nullable=False, default="English", server_default="English"
    )

    messages: Mapped[list["ChatMessage"]] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="ChatMessage.created_at",
    )

    def __repr__(self) -> str:
        return (
            f"<ChatSession id={self.id} session_id={self.session_id!r} "
            f"customer_name={self.customer_name!r} "
            f"customer_language={self.customer_language!r}>"
        )

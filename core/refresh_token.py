from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database.connection import Base
from datetime import datetime, timezone


class RefreshToken(Base): #integrazione SQL alchemi Base class
    
    __tablename__="refresh_tokens"
    
    # SQLAlchemy mapping
    _jti: Mapped[str] = mapped_column("jti", String(36), primary_key=True)
    _userid: Mapped[str] = mapped_column("userid", String(36), ForeignKey("users.userid"),nullable=False)
    _expires_at: Mapped[datetime] = mapped_column("expires_at", DateTime(timezone=True), nullable=False)
    _is_revoked: Mapped[bool] = mapped_column("is_revoked", Boolean, nullable=False, default=False)
    _created_at: Mapped[datetime] = mapped_column("created_at", DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))

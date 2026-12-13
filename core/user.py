
from datetime import datetime
from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from database.connection import Base

class User(Base): #integrazione SQL alchemi Base class
    __tablename__="users"
    
    # SQLAlchemy mapping
    _userid: Mapped[str] = mapped_column("userid", String(36), primary_key=True)
    _username: Mapped[str] = mapped_column("username", String(50), nullable=False, unique=True)
    _email: Mapped[str] = mapped_column("email", String(255), nullable=False, unique=True)
    _password_hash: Mapped[str] = mapped_column("password_hash", String(255), nullable=False)
    _first_name: Mapped[str] = mapped_column("first_name", String(100), nullable=False)
    _last_name: Mapped[str] = mapped_column("last_name", String(100), nullable=False)
    _role: Mapped[str] = mapped_column("role", String(30), nullable=False)
    _is_active: Mapped[bool] = mapped_column("is_active", Boolean, nullable=False, default=True)
    _created_at: Mapped[datetime] = mapped_column("created_at", DateTime(timezone=True), nullable=False)

    def __init__(self, userid, username, email, password_hash, first_name, last_name, role, is_active, created_at):
        self._userid = userid
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.first_name = first_name
        self.last_name = last_name
        self.role = role
        self.is_active = is_active
        self.created_at = created_at
    def get_full_name(self):
        return f"{self._first_name} {self._last_name}"
    #def is_admin(self): 
     #   return self._role=="Administrator"
    #def can_login(self): 
     #   return self._is_active and self._role in("Administrator", "Customer")

    @property
    def userid(self):
        return self._userid

    @property
    def username(self):
        return self._username
    @username.setter
    def username(self,value):
        if not value or not value.strip():
            raise ValueError("Username mandatory")
        self._username = value.strip()
    
    @property
    def email(self):
        return self._email
    @email.setter
    def email(self,value):
        if not value or not value.strip() or "@" not in value:
            raise ValueError("email not valid")
        self._email = value.strip()

    @property
    def password_hash(self):
        return self._password_hash
    @password_hash.setter
    def password_hash(self,value):
        if not value or not value.strip():
            raise ValueError("password_hash mandatory")
        self._password_hash = value.strip()
    
    @property
    def first_name(self):
        return self._first_name
    @first_name.setter
    def first_name(self,value):
        if not value or not value.strip():
            raise ValueError("first_name mandatory")
        self._first_name = value.strip()

    @property
    def last_name(self):
        return self._last_name
    @last_name.setter
    def last_name(self,value):
        if not value or not value.strip():
            raise ValueError("last_name mandatory")
        self._last_name = value.strip()

    @property
    def role(self):
        return self._role
    @role.setter
    def role(self,value):
        if value not in ("Administrator","Customer"):
            raise ValueError("role manot valid")
        self._role= value

    @property
    def is_active(self):
        return self._is_active
    @is_active.setter
    def is_active(self,value):
        if not isinstance(value, bool):
            raise ValueError("Boolean value required")
        self._is_active = value

    @property
    def created_at(self):
        return self._created_at
    @created_at.setter
    def created_at(self,value):
        if not isinstance(value, datetime):
            raise TypeError("datetime value required")
        self._created_at = value
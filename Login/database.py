
from core.user import User
from database.connection import get_session
from core.refresh_token import RefreshToken
from sqlalchemy import update

class DatabaseUsers:

    def add_user(self, user: User):
        if not isinstance(user, User):
            raise TypeError("User object required")

        with get_session() as session:
            existing_user = session.query(User).filter_by(
                _username=user.username
            ).first()

            if existing_user is not None:
                raise ValueError("User already registered")

            session.add(user)
            session.commit()

    def search_user(self, username: str) -> User | None:
        with get_session() as session:
            return session.query(User).filter_by(
                _username=username
            ).first()

    def search_user_by_id(self, userid: str) -> User | None:
        with get_session() as session:
            return session.query(User).filter_by(
                _userid=userid
            ).first()

    def delete_user(self, username: str) -> bool:
        with get_session() as session:
            user = session.query(User).filter_by(
                _username=username
            ).first()

            if user is None:
                return False

            session.delete(user)
            session.commit()
            return True

    def get_all_users(self) -> list[User]:
        with get_session() as session:
            return session.query(User).all()

    def search_email(self, email: str) -> User | None:
        with get_session() as session:
            return session.query(User).filter(
                User._email.ilike(email)
            ).first()
    
    def update_user(self, user: User) -> bool:
        with get_session() as session:
            existing_user = session.merge(user)
            session.commit()
            return True
            
            
class DatabaseRefreshTokens:
    def add_refresh_token(self, token: RefreshToken):
        if not isinstance(token, RefreshToken):
            raise TypeError("RefreshToken object required")

        with get_session() as session:
            session.add(token)
            session.commit()

    def search_token(self, jti: str ) -> RefreshToken | None:
        with get_session() as session:
            return session.query(RefreshToken).filter_by(_jti=jti
            ).first()

    def revoke_token(self, jti:str) -> bool:
        with get_session() as session:
            token = session.query(RefreshToken).filter_by(
                _jti=jti
            ).first()

            if token is None:
                return False

            token._is_revoked = True
            session.commit()
            return True

    def is_token_revoked(self, jti:str) -> bool | None:
        with get_session() as session:
            token = session.query(RefreshToken).filter_by(
                _jti=jti
            ).first()

            if token is None:
                return None

            return token._is_revoked

    def rotate_token(self, old_jti: str, new_token: RefreshToken) -> bool:

        with get_session() as session:
            try:
                result = session.execute(
                    update(RefreshToken)
                    .where(
                        RefreshToken._jti == old_jti,
                        RefreshToken._is_revoked.is_(False)
                    )
                    .values(_is_revoked=True)
                )

                if result.rowcount != 1:
                    return False

                session.add(new_token)
                session.commit()

                return True

            except Exception:
                session.rollback()
                raise
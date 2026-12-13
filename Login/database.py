
from core.user import User
from database.connection import get_session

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

    #def user_exists(self, username: str) -> bool:
     #   with get_session() as session:
      #      return session.query(User).filter_by(
       #         _username=username
        #    ).first() is not None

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
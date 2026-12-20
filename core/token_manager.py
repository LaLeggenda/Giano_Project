
import os
import jwt
import uuid

from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

from core.refresh_token import RefreshToken
from Login.database import DatabaseRefreshTokens, DatabaseUsers


load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY not configured")

JWT_ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7


class TokenManager:

    def generate_access_token(self, user):
        now = datetime.now(timezone.utc)

        payload = {
            "sub": str(user.userid),
            "role": user.role,
            "type": "access",
            "iat": now,
            "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        }

        token = jwt.encode(
            payload,
            JWT_SECRET_KEY,
            algorithm=JWT_ALGORITHM
        )

        return token


    def generate_refresh_token(self, user):
        now = datetime.now(timezone.utc)

        jti = str(uuid.uuid4())
        exp = now + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)

        payload = {
            "sub": str(user.userid),
            "role": user.role,
            "type": "refresh",
            "iat": now,
            "jti": jti,
            "exp": exp
        }

        token = jwt.encode(
            payload,
            JWT_SECRET_KEY,
            algorithm=JWT_ALGORITHM
        )

        refresh_token = RefreshToken(
            _jti=jti,
            _userid=str(user.userid),
            _expires_at=exp,
            _is_revoked=False
        )

        return token, refresh_token


    def verify_token(self, token, expected_type):
        try:
            payload = jwt.decode(
                token,
                JWT_SECRET_KEY,
                algorithms=[JWT_ALGORITHM]
            )

            if payload.get("type") != expected_type:
                return None

            return payload

        except jwt.InvalidTokenError:
            return None


    def refresh_tokens(self, refresh_token):

        # 1. Verify JWT
        payload = self.verify_token(refresh_token, "refresh")

        if payload is None:
            return {
                "success": False,
                "message": "Invalid refresh token"
            }

        # 2. Verify refresh token in database
        old_jti = payload.get("jti")

        dbr = DatabaseRefreshTokens()

        if not old_jti:
            return {
                "success": False,
                "message": "Invalid refresh token"
            }

        # 3. Retrieve associated user
        userid = payload.get("sub")

        dbu = DatabaseUsers()
       
        user = dbu.search_user_by_id(userid)

        if user is None or not user.is_active:
            return {
                "success": False,
                "message": "Invalid refresh token"
            }

        # 4. Generate new tokens
        new_access_token = self.generate_access_token(user)
        new_refresh_jwt, new_refresh_token = self.generate_refresh_token(user)

        # 5. Revoke old refresh token
        success = dbr.rotate_token(old_jti, new_refresh_token)
        if not success:
            return {
                "success": False,
                "message": "Invalid refresh token"
            }
        # 6. Return new tokens
        return {
            "success": True,
            "message": "Tokens refreshed",
            "access_token": new_access_token,
            "refresh_token": new_refresh_jwt
        }

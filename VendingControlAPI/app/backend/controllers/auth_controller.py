from fastapi import Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select
from app.backend.database.session import get_session
from app.backend.models.users import Users
from app.backend.schemas.schemas_requests import UserLogin
from app.backend.schemas.schemas_response import TokenResponse
from app.backend.security.auth_utils import (
    verify_password,
    create_access_token,
    create_refresh_token,
    refresh_tokens,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


def login_user(login_data: UserLogin, session: Session) -> TokenResponse:
    '''
    Авторизация пользователя
    '''
    try:
        sql = select(Users).where(Users.email == login_data.email)
        user = session.exec(sql).first()

        if not user or not verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Некорректный логин или пароль"
            )

        access_token = create_access_token(data={"sub": user.email, "role": user.role})
        refresh_token = create_refresh_token(data={"sub": user.email})

        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            refresh_token=refresh_token,
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Ошибка: нарушение целостности данных")
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Внутренняя ошибка сервера: {str(e)}")
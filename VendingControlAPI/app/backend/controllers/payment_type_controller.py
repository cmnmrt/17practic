from typing import List, Optional
from fastapi import Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.backend.database.session import get_session
from app.backend.models import PaymentType


def get_payment_type_by_id(id, session) -> PaymentType:
    '''
    Поиск типа оплаты по ID
    :param id:
    :param session:
    :return: PaymentType
    '''
    try:
        result = session.get(PaymentType, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def add_payment_type(data, session) -> Optional[PaymentType]:
    '''
    Добавление типа оплаты
    :param data:
    :param session:
    :return: data
    '''
    try:
        obj = PaymentType(
            type=data.type
        )
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Ошибка: нарушение целостности данных")
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Внутренняя ошибка сервера: {str(e)}")


def delete_payment_type(id, session) -> str:
    '''
    Удаление типа оплаты
    :param id:
    :param session:
    :return: str
    '''
    try:
        result = session.get(PaymentType, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        session.delete(result)
        session.commit()
        return "Удаление выполнено"
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def update_payment_type(id, data, session) -> PaymentType:
    '''
    Изменение типа оплаты
    :param data:
    :param session:
    :return: PaymentType
    '''
    try:
        result = session.get(PaymentType, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        for key, value in data.dict(exclude_unset=True).items():
            setattr(result, key, value)
        session.commit()
        session.refresh(result)
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def show_payment_type(session: Session, page: int = 1, size: int = 10) -> Page[PaymentType]:
    '''
    Вывод информации о типах оплаты
    :param session:
    :param page
    :param size
    :return: List[PaymentType]
    '''
    try:
        sql = select(PaymentType)
        return paginate(session, sql)
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")
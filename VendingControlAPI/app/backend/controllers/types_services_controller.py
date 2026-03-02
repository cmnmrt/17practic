from typing import List, Optional
from fastapi import Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.backend.database.session import get_session
from app.backend.models import TypesServices


def get_types_services_by_id(id, session) -> TypesServices:
    '''
    Поиск типов сервиса по ID
    :param id:
    :param session:
    :return: Sales
    '''
    try:
        result = session.get(TypesServices, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def add_types_services(data, session) -> Optional[TypesServices]:
    '''
    Добавление типов сервиса
    :param data:
    :param session:
    :return: data
    '''
    try:
        obj = TypesServices(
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


def delete_types_services(id, session) -> str:
    '''
    Удаление типов сервиса
    :param id:
    :param session:
    :return: str
    '''
    try:
        result = session.get(TypesServices, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        session.delete(result)
        session.commit()
        return "Удаление выполнено"
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def update_types_services(id, data, session) -> TypesServices:
    '''
    Изменение типов сервиса
    :param data:
    :param session:
    :return: TypesServices
    '''
    try:
        result = session.get(TypesServices, id)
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


def show_types_services(session: Session, page: int = 1, size: int = 10) -> Page[TypesServices]:
    '''
    Вывод информации о типах сервиса
    :param session:
    :param page
    :param size
    :return: List[TypesServices]
    '''
    try:
        sql = select(TypesServices)
        return paginate(session, sql)
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")
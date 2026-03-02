from typing import List, Optional
from fastapi import Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.backend.database.session import get_session
from app.backend.models import Maintenance


def get_maintenance_by_id(id, session) -> Maintenance:
    '''
    Поиск обслуживания по ID
    :param id:
    :param session:
    :return: Maintenance
    '''
    try:
        result = session.get(Maintenance, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def add_maintenance(data, session) -> Optional[Maintenance]:
    '''
    Добавление обслуживания
    :param data:
    :param session:
    :return: data
    '''
    try:
        obj = Maintenance(
            machine_id=data.machine_id,
            maintenance_date=data.maintenance_date,
            work_description=data.work_description,
            problems_found=data.problems_found,
            performer_id=data.performer_id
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


def delete_maintenance(id, session) -> str:
    '''
    Удаление обслуживания
    :param id:
    :param session:
    :return: str
    '''
    try:
        result = session.get(Maintenance, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        session.delete(result)
        session.commit()
        return "Удаление выполнено"
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def update_maintenance(id, data, session) -> Maintenance:
    '''
    Изменение обслуживания
    :param data:
    :param session:
    :return: Maintenance
    '''
    try:
        result = session.get(Maintenance, id)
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


def show_maintenance(session: Session, page: int = 1, size: int = 10) -> Page[Maintenance]:
    '''
    Вывод информации о обслуживаниях
    :param session:
    :param page
    :param size
    :return: List[Maintenance]
    '''
    try:
        sql = select(Maintenance)
        return paginate(session, sql)
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")
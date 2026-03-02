from typing import List, Optional
from fastapi import Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.backend.database.session import get_session
from app.backend.models import MachineProducts


def get_machine_products_by_id(id, session) -> MachineProducts:
    '''
    Поиск продукта в машине по ID
    :param id:
    :param session:
    :return: MachineProducts
    '''
    try:
        result = session.get(MachineProducts, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def add_machine_products(data, session) -> Optional[MachineProducts]:
    '''
    Добавление продукта в машине
    :param data:
    :param session:
    :return: data
    '''
    try:
        obj = MachineProducts(
            machine_id=data.machine_id,
            product_id=data.product_id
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


def delete_machine_products(id, session) -> str:
    '''
    Удаление продукта в машине
    :param id:
    :param session:
    :return: str
    '''
    try:
        result = session.get(MachineProducts, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        session.delete(result)
        session.commit()
        return "Удаление выполнено"
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def update_machine_products(id, data, session) -> MachineProducts:
    '''
    Изменение продукта в машине
    :param data:
    :param session:
    :return: MachineProducts
    '''
    try:
        result = session.get(MachineProducts, id)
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


def show_machine_products(session: Session, page: int = 1, size: int = 10) -> Page[MachineProducts]:
    '''
    Вывод информации о продукта в машине
    :param session:
    :param page
    :param size
    :return: List[MachineProducts]
    '''
    try:
        sql = select(MachineProducts)
        return paginate(session, sql)
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")
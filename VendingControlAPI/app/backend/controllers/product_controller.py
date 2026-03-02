from typing import List, Optional
from fastapi import Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.backend.database.session import get_session
from app.backend.models import Product


def get_product_by_id(id, session) -> Product:
    '''
    Поиск продукта по ID
    :param id:
    :param session:
    :return: Product
    '''
    try:
        result = session.get(Product, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        return result
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def add_product(data, session) -> Optional[Product]:
    '''
    Добавление продукта
    :param data:
    :param session:
    :return: data
    '''
    try:
        obj = Product(
            product_name=data.product_name,
            description=data.description,
            price=data.price,
            quantity=data.quantity,
            minimum_stock=data.minimum_stock,
            sales_tendency=data.sales_tendency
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


def delete_product(id, session) -> str:
    '''
    Удаление продукта
    :param id:
    :param session:
    :return: str
    '''
    try:
        result = session.get(Product, id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID не найден")
        session.delete(result)
        session.commit()
        return "Удаление выполнено"
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")


def update_product(id, data, session) -> Product:
    '''
    Изменение продукта
    :param data:
    :param session:
    :return: Product
    '''
    try:
        result = session.get(Product, id)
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


def show_products(session: Session, page: int = 1, size: int = 10) -> Page[Product]:
    '''
    Вывод информации о продуктах
    :param session:
    :param page
    :param size
    :return: List[Product]
    '''
    try:
        sql = select(Product)
        return paginate(session, sql)
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Внутренняя ошибка сервера: {str(e)}")
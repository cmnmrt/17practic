from fastapi import Depends, status, APIRouter
from fastapi_pagination import Page
from sqlmodel import Session
from app.backend.controllers.payment_type_controller import *
from app.backend.database.session import get_session
from app.backend.models.users import Users
from app.backend.schemas.schemas_requests import PaymentTypeCreate
from app.backend.security.auth_deps import require_roles, get_current_user

router = APIRouter()


@router.get('/payment_type/{payment_type_id}',
            summary="Получить тип оплаты по ID",
            description='Поиск типа оплаты по ID')
def router_get_payment_type_by_id(
        machine_products_id: int,
        session: Session = Depends(get_session)
):
    return get_payment_type_by_id(machine_products_id, session)


@router.post('/payment_type',
             status_code=status.HTTP_201_CREATED,
             summary="Добавить тип оплаты",
             description='Добавление типа оплаты')
def router_add_payment_type(
        data: PaymentTypeCreate,
        session: Session = Depends(get_session)
):
    return add_payment_type(data, session)


@router.delete('/payment_type/{payment_type_id}',
               status_code=status.HTTP_204_NO_CONTENT,
               summary="Удалить тип оплаты",
               description='Удаление типа оплаты')
def router_delete_payment_type(
        machine_products_id: int,
        session: Session = Depends(get_session)
):
    return delete_payment_type(machine_products_id, session)


@router.put('/payment_type/{payment_type_id}',
            status_code=status.HTTP_200_OK,
            summary="Обновить данные типа оплаты",
            description='Изменение типа оплаты')
def router_update_payment_type(
        machine_products_id: int,
        data: PaymentType,
        session: Session = Depends(get_session)
):
    return update_payment_type(machine_products_id, data, session)


@router.get('/payment_type',
            summary="Получить список типов оплаты",
            description='Вывод информации о типах оплаты',
            response_model=Page[PaymentType])
def router_show_payment_type(
        session: Session = Depends(get_session),
        page: int = 1,
        size: int = 10
):
    return show_payment_type(session, page, size)

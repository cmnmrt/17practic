from fastapi import Depends, status, APIRouter
from fastapi_pagination import Page
from sqlmodel import Session
from app.backend.controllers.time_zone_controller import *
from app.backend.database.session import get_session
from app.backend.models.users import Users
from app.backend.schemas.schemas_requests import TimeZoneCreate
from app.backend.security.auth_deps import require_roles, get_current_user

router = APIRouter()


@router.get('/time_zone/{time_zone_id}',
            summary="Получить часовой пояс по ID",
            description='Поиск часового пояса по ID')
def router_get_time_zone_by_id(
        time_zone_id: int,
        session: Session = Depends(get_session)
):
    return get_time_zone_by_id(time_zone_id, session)


@router.post('/time_zone',
             status_code=status.HTTP_201_CREATED,
             summary="Добавить часовой пояс машины",
             description='Добавление часового пояса')
def router_add_time_zone(
        data: TimeZoneCreate,
        session: Session = Depends(get_session)
):
    return add_time_zone(data, session)


@router.delete('/time_zone/{time_zone_id}',
               status_code=status.HTTP_204_NO_CONTENT,
               summary="Удалить часовой пояс",
               description='Удаление часового пояса')
def router_delete_time_zone(
        time_zone_id: int,
        session: Session = Depends(get_session)
):
    return delete_time_zone(time_zone_id, session)


@router.put('/time_zone/{time_zone_id}',
            status_code=status.HTTP_200_OK,
            summary="Обновить данные часового пояса",
            description='Изменение часового пояса')
def router_update_time_zone(
        time_zone_id: int,
        data: TimeZone,
        session: Session = Depends(get_session)
):
    return update_time_zone(time_zone_id, data, session)


@router.get('/time_zone',
            summary="Получить список часовых поясов",
            description='Вывод информации о часовых поясах',
            response_model=Page[TimeZone])
def router_show_time_zone(
        session: Session = Depends(get_session),
        page: int = 1,
        size: int = 10
):
    return show_time_zone(session, page, size)
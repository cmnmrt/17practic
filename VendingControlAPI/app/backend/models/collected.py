from datetime import date

from sqlmodel import SQLModel, Field


class Collected(SQLModel, table=True):
    collected_id: int = Field(primary_key=True, default=None)
    machine_id: int = Field(foreign_key='vendingmachines.machine_id')
    total_sum: int
    date_collected: date

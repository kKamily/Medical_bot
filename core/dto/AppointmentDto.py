from typing import NamedTuple


class AppointmentDto(NamedTuple):
    appointment_id: int
    user_id: int
    specialist_type_id: int
    specialist_type: str
    specialist_id: int
    specialist: str
    date: str
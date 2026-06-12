from sqlalchemy import select, delete, update

from core.db.database import async_session
from core.db.models import User, Appointment, FAQ, AILog, Specialist, SpecialistTypes
from core.dto.AppointmentDto import AppointmentDto


async def init_faq():
    async with async_session() as session:
        result = await session.execute(select(FAQ))
        faqs = result.scalars().all()
        if not faqs:
            session.add_all([
                FAQ(question="Как записаться к врачу?", answer="Выберите специалиста и дату."),
                FAQ(question="Можно ли отменить запись?", answer="Да, в разделе 'Мои записи'."),
                FAQ(question="Где посмотреть свои записи?", answer="В меню 'Мои записи'.")
            ])
            await session.commit()

async def init_specialists():
    async with async_session() as session:
        result = await session.execute(select(SpecialistTypes))
        specialist_types = result.scalars().all()
        if not specialist_types:
            session.add_all([
                SpecialistTypes(id=1, name="Офтальмолог"),
                SpecialistTypes(id=2, name="Эндокринолог"),
                SpecialistTypes(id=3, name="Уролог"),
                SpecialistTypes(id=4, name="Невролог"),
                SpecialistTypes(id=5, name="Терапевт"),
                SpecialistTypes(id=6, name="Кардиолог")
            ])
            await session.commit()
        result = await session.execute(select(Specialist))
        specialists = result.scalars().all()
        if not specialists:
            session.add_all([
                Specialist(name="Хисанова Лилия Ромилевна", specialist_type_id=1),
                Specialist(name="Вахитова Диана Шамилевна", specialist_type_id=2),
                Specialist(name="Вагапова Гульнара Рифатовна", specialist_type_id=2),
                Specialist(name="Губаева Альфия Габдулахатовна", specialist_type_id=2),
                Specialist(name="Камалетдинов Марат Ринатович", specialist_type_id=3),
                Specialist(name="Маливанов Иван Васильевич", specialist_type_id=4),
                Specialist(name="Шишкина Наталья Викторовна", specialist_type_id=4),
                Specialist(name="Сайхунов Марат Валиуллович", specialist_type_id=4),
                Specialist(name="Болотина Римма Вячеславовна", specialist_type_id=5),
                Specialist(name="Мансурова Ильгиза Исхаковна", specialist_type_id=5),
                Specialist(name="Галеев Айрат Адгамович", specialist_type_id=6),
                Specialist(name="Галявич Альберт Сарварович", specialist_type_id=6),
                Specialist(name="Набиуллина Татьяна Александровна", specialist_type_id=6),
            ])
            await session.commit()

async def get_user(telegram_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        return result.scalar_one_or_none()

async def save_user(user: User):
    async with async_session() as session:
        session.add(user)
        await session.commit()

async def save_appointment(appointment: Appointment):
    async with async_session() as session:
        session.add(appointment)
        await session.commit()

async def get_appointments(telegram_id: int):
    # db.query(Appointment).filter(Appointment.user_id == message.from_user.id).all()
    async with async_session() as session:
        result = await session.execute(
            select(Appointment).where(Appointment.user_id == telegram_id)
        )
        data = []
        for appointment in result.scalars().all():
            data.append(AppointmentDto(
                appointment_id=appointment.id,
                user_id=appointment.user_id,
                specialist_type_id=appointment.specialist_type_id,
                specialist_type=await get_specialist_type_by_id(appointment.specialist_type_id),
                specialist_id=appointment.specialist_id,
                specialist=await get_specialist_by_id(appointment.specialist_id),
                date=appointment.date
            ))
        return data

async def get_appointment_by_id(appointment_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(Appointment).where(Appointment.id == appointment_id)
        )
        appointment = result.scalar_one_or_none()
        dto = AppointmentDto(
                appointment_id=appointment.id,
                user_id=appointment.user_id,
                specialist_type_id=appointment.specialist_type_id,
                specialist_type=await get_specialist_type_by_id(appointment.specialist_type_id),
                specialist_id=appointment.specialist_id,
                specialist=await get_specialist_by_id(appointment.specialist_id),
                date=appointment.date
            )
        return dto

async def get_appointments_by_id(appointment_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(Appointment).where(Appointment.id == appointment_id)
        )
        return result.scalar_one_or_none()

async def delete_appointment(appointment_id: int):
    async with async_session() as session:
        await session.execute(
            delete(Appointment).where(Appointment.id == appointment_id)
        )
        await session.commit()

async def update_appointment(record_id: int, new_date: str, new_specialist_id: int):
    async with async_session() as session:
        await session.execute(
            update(Appointment)
            .where(Appointment.id == record_id)
            .values(date=new_date, specialist_id=new_specialist_id)
        )
        await session.commit()

async def log_ai_answer(log: AILog):
    async with async_session() as session:
        session.add(log)
        await session.commit()

async def get_specialists():
    async with async_session() as session:
        result = await session.execute(select(Specialist))
        specialists = result.scalars().all()
        return specialists

async def get_specialist_by_name(name: str):
    async with async_session() as session:
        result = await session.execute(
            select(Specialist).where(Specialist.name == name)
        )
        specialist = result.scalar_one_or_none()
        return specialist

async def get_specialist_by_id(specialist_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(Specialist).where(Specialist.id == specialist_id)
        )
        specialist = result.scalar_one_or_none()
        return specialist

async def get_specialists_by_type(type_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(Specialist).where(Specialist.specialist_type_id == type_id)
        )
        specialists = result.scalars().all()
        return specialists

async def get_specialist_types():
    async with async_session() as session:
        result = await session.execute(select(SpecialistTypes))
        specialists = result.scalars().all()
        return specialists

async def get_specialist_type_by_name(name: str):
    async with async_session() as session:
        result = await session.execute(
            select(SpecialistTypes).where(SpecialistTypes.name == name)
        )
        specialist = result.scalar_one_or_none()
        return specialist

async def get_specialist_type_by_id(type_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(SpecialistTypes).where(SpecialistTypes.id == type_id)
        )
        specialist_type = result.scalar_one_or_none()
        return specialist_type

async def get_specialist_type_names():
    async with async_session() as session:
        result = await session.execute(select(SpecialistTypes))
        specialists = result.scalars().all()
        return specialists
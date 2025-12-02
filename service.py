from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_focus_sessions_id(db: Session, id: int):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    focus_sessions_one = query.first()

    focus_sessions_one = (
        (
            focus_sessions_one.to_dict()
            if hasattr(focus_sessions_one, "to_dict")
            else vars(focus_sessions_one)
        )
        if focus_sessions_one
        else focus_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_one": focus_sessions_one},
    }
    return res


async def get_user_settings(db: Session):

    query = db.query(models.UserSettings)

    user_settings_all = query.all()
    user_settings_all = (
        [new_data.to_dict() for new_data in user_settings_all]
        if user_settings_all
        else user_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_all": user_settings_all},
    }
    return res


async def post_focus_sessions(db: Session, raw_data: schemas.PostFocusSessions):
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: int = raw_data.duration_minutes
    interrupted: int = raw_data.interrupted

    record_to_be_added = {
        "task_id": task_id,
        "user_id": user_id,
        "end_time": end_time,
        "start_time": start_time,
        "interrupted": interrupted,
        "duration_minutes": duration_minutes,
    }
    new_focus_sessions = models.FocusSessions(**record_to_be_added)
    db.add(new_focus_sessions)
    db.commit()
    db.refresh(new_focus_sessions)
    focus_sessions_inserted_record = new_focus_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_inserted_record": focus_sessions_inserted_record},
    }
    return res


async def put_focus_sessions_id(db: Session, raw_data: schemas.PutFocusSessionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: int = raw_data.duration_minutes
    interrupted: int = raw_data.interrupted

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))
    focus_sessions_edited_record = query.first()

    if focus_sessions_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "user_id": user_id,
            "end_time": end_time,
            "start_time": start_time,
            "interrupted": interrupted,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(focus_sessions_edited_record, key, value)

        db.commit()
        db.refresh(focus_sessions_edited_record)

        focus_sessions_edited_record = (
            focus_sessions_edited_record.to_dict()
            if hasattr(focus_sessions_edited_record, "to_dict")
            else vars(focus_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_edited_record": focus_sessions_edited_record},
    }
    return res


async def post_notebooks(db: Session, raw_data: schemas.PostNotebooks):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "color_hex": color_hex,
        "created_at": created_at,
        "is_default": is_default,
    }
    new_notebooks = models.Notebooks(**record_to_be_added)
    db.add(new_notebooks)
    db.commit()
    db.refresh(new_notebooks)
    notebooks_inserted_record = new_notebooks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_inserted_record": notebooks_inserted_record},
    }
    return res


async def put_notebooks_id(db: Session, raw_data: schemas.PutNotebooksId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))
    notebooks_edited_record = query.first()

    if notebooks_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "color_hex": color_hex,
            "created_at": created_at,
            "is_default": is_default,
        }.items():
            setattr(notebooks_edited_record, key, value)

        db.commit()
        db.refresh(notebooks_edited_record)

        notebooks_edited_record = (
            notebooks_edited_record.to_dict()
            if hasattr(notebooks_edited_record, "to_dict")
            else vars(notebooks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_edited_record": notebooks_edited_record},
    }
    return res


async def delete_notebooks_id(db: Session, id: int):

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notebooks_deleted = record_to_delete.to_dict()
    else:
        notebooks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_deleted": notebooks_deleted},
    }
    return res


async def post_subtasks(db: Session, raw_data: schemas.PostSubtasks):
    task_id: int = raw_data.task_id
    title: str = raw_data.title
    is_complete: int = raw_data.is_complete
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "task_id": task_id,
        "created_at": created_at,
        "is_complete": is_complete,
    }
    new_subtasks = models.Subtasks(**record_to_be_added)
    db.add(new_subtasks)
    db.commit()
    db.refresh(new_subtasks)
    subtasks_inserted_record = new_subtasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_inserted_record": subtasks_inserted_record},
    }
    return res


async def delete_subtasks_id(db: Session, id: int):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subtasks_deleted = record_to_delete.to_dict()
    else:
        subtasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_deleted": subtasks_deleted},
    }
    return res


async def get_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    user_settings_one = query.first()

    user_settings_one = (
        (
            user_settings_one.to_dict()
            if hasattr(user_settings_one, "to_dict")
            else vars(user_settings_one)
        )
        if user_settings_one
        else user_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_one": user_settings_one},
    }
    return res


async def post_user_settings(db: Session, raw_data: schemas.PostUserSettings):
    user_id: int = raw_data.user_id
    theme: str = raw_data.theme
    pomodoro_duration: int = raw_data.pomodoro_duration
    break_duration: int = raw_data.break_duration
    receive_daily_quote: int = raw_data.receive_daily_quote

    record_to_be_added = {
        "theme": theme,
        "user_id": user_id,
        "break_duration": break_duration,
        "pomodoro_duration": pomodoro_duration,
        "receive_daily_quote": receive_daily_quote,
    }
    new_user_settings = models.UserSettings(**record_to_be_added)
    db.add(new_user_settings)
    db.commit()
    db.refresh(new_user_settings)
    user_settings_inserted_record = new_user_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_inserted_record": user_settings_inserted_record},
    }
    return res


async def put_user_settings_id(db: Session, raw_data: schemas.PutUserSettingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    theme: str = raw_data.theme
    pomodoro_duration: int = raw_data.pomodoro_duration
    break_duration: int = raw_data.break_duration
    receive_daily_quote: int = raw_data.receive_daily_quote

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))
    user_settings_edited_record = query.first()

    if user_settings_edited_record:
        for key, value in {
            "id": id,
            "theme": theme,
            "user_id": user_id,
            "break_duration": break_duration,
            "pomodoro_duration": pomodoro_duration,
            "receive_daily_quote": receive_daily_quote,
        }.items():
            setattr(user_settings_edited_record, key, value)

        db.commit()
        db.refresh(user_settings_edited_record)

        user_settings_edited_record = (
            user_settings_edited_record.to_dict()
            if hasattr(user_settings_edited_record, "to_dict")
            else vars(user_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_edited_record": user_settings_edited_record},
    }
    return res


async def delete_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_settings_deleted = record_to_delete.to_dict()
    else:
        user_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_deleted": user_settings_deleted},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_subtasks(db: Session):

    query = db.query(models.Subtasks)

    subtasks_all = query.all()
    subtasks_all = (
        [new_data.to_dict() for new_data in subtasks_all]
        if subtasks_all
        else subtasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_all": subtasks_all},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    user_id: int = raw_data.user_id
    notebook_id: int = raw_data.notebook_id
    title: str = raw_data.title
    priority_quadrant: str = raw_data.priority_quadrant
    status: str = raw_data.status
    due_date: str = convert_to_datetime(raw_data.due_date)
    recurrence_rule: str = raw_data.recurrence_rule

    record_to_be_added = {
        "title": title,
        "status": status,
        "user_id": user_id,
        "due_date": due_date,
        "notebook_id": notebook_id,
        "recurrence_rule": recurrence_rule,
        "priority_quadrant": priority_quadrant,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    notebook_id: int = raw_data.notebook_id
    title: str = raw_data.title
    priority_quadrant: str = raw_data.priority_quadrant
    status: str = raw_data.status
    due_date: str = convert_to_datetime(raw_data.due_date)
    recurrence_rule: str = raw_data.recurrence_rule

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "user_id": user_id,
            "due_date": due_date,
            "notebook_id": notebook_id,
            "recurrence_rule": recurrence_rule,
            "priority_quadrant": priority_quadrant,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_notebooks(db: Session):

    query = db.query(models.Notebooks)

    notebooks_all = query.all()
    notebooks_all = (
        [new_data.to_dict() for new_data in notebooks_all]
        if notebooks_all
        else notebooks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_all": notebooks_all},
    }
    return res


async def put_subtasks_id(db: Session, raw_data: schemas.PutSubtasksId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    title: str = raw_data.title
    is_complete: int = raw_data.is_complete
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))
    subtasks_edited_record = query.first()

    if subtasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "task_id": task_id,
            "created_at": created_at,
            "is_complete": is_complete,
        }.items():
            setattr(subtasks_edited_record, key, value)

        db.commit()
        db.refresh(subtasks_edited_record)

        subtasks_edited_record = (
            subtasks_edited_record.to_dict()
            if hasattr(subtasks_edited_record, "to_dict")
            else vars(subtasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_edited_record": subtasks_edited_record},
    }
    return res


async def get_focus_sessions(db: Session):

    query = db.query(models.FocusSessions)

    focus_sessions_all = query.all()
    focus_sessions_all = (
        [new_data.to_dict() for new_data in focus_sessions_all]
        if focus_sessions_all
        else focus_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_all": focus_sessions_all},
    }
    return res


async def get_subtasks_id(db: Session, id: int):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    subtasks_one = query.first()

    subtasks_one = (
        (
            subtasks_one.to_dict()
            if hasattr(subtasks_one, "to_dict")
            else vars(subtasks_one)
        )
        if subtasks_one
        else subtasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_one": subtasks_one},
    }
    return res


async def delete_focus_sessions_id(db: Session, id: int):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        focus_sessions_deleted = record_to_delete.to_dict()
    else:
        focus_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_deleted": focus_sessions_deleted},
    }
    return res


async def get_notebooks_id(db: Session, id: int):

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))

    notebooks_one = query.first()

    notebooks_one = (
        (
            notebooks_one.to_dict()
            if hasattr(notebooks_one, "to_dict")
            else vars(notebooks_one)
        )
        if notebooks_one
        else notebooks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_one": notebooks_one},
    }
    return res

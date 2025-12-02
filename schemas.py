from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    pomodoro_duration: Optional[int]=None
    break_duration: Optional[int]=None
    receive_daily_quote: Optional[int]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    pomodoro_duration: Optional[int]=None
    break_duration: Optional[int]=None
    receive_daily_quote: Optional[int]=None
    class Config:
        from_attributes = True


class Notebooks(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadNotebooks(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    notebook_id: Optional[int]=None
    title: Optional[str]=None
    priority_quadrant: Optional[str]=None
    status: Optional[str]=None
    due_date: Optional[Any]=None
    recurrence_rule: Optional[str]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    notebook_id: Optional[int]=None
    title: Optional[str]=None
    priority_quadrant: Optional[str]=None
    status: Optional[str]=None
    due_date: Optional[Any]=None
    recurrence_rule: Optional[str]=None
    class Config:
        from_attributes = True


class Subtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_complete: Optional[int]=None
    created_at: Optional[Any]=None


class ReadSubtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_complete: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[int]=None
    interrupted: Optional[int]=None


class ReadFocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[int]=None
    interrupted: Optional[int]=None
    class Config:
        from_attributes = True




class PostFocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[int]=None
    interrupted: Optional[int]=None

    class Config:
        from_attributes = True



class PutFocusSessionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[int]=None
    interrupted: Optional[int]=None

    class Config:
        from_attributes = True



class PostNotebooks(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotebooksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_complete: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    pomodoro_duration: Optional[int]=None
    break_duration: Optional[int]=None
    receive_daily_quote: Optional[int]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    theme: Optional[str]=None
    pomodoro_duration: Optional[int]=None
    break_duration: Optional[int]=None
    receive_daily_quote: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    notebook_id: Optional[int]=None
    title: Optional[str]=None
    priority_quadrant: Optional[str]=None
    status: Optional[str]=None
    due_date: Optional[str]=None
    recurrence_rule: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    notebook_id: Optional[int]=None
    title: Optional[str]=None
    priority_quadrant: Optional[str]=None
    status: Optional[str]=None
    due_date: Optional[str]=None
    recurrence_rule: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubtasksId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_complete: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for get_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for get_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

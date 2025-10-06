from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_contact_submissions(db: Session):

    query = db.query(models.ContactSubmissions)

    contact_submissions_all = query.all()
    contact_submissions_all = (
        [new_data.to_dict() for new_data in contact_submissions_all]
        if contact_submissions_all
        else contact_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_all": contact_submissions_all},
    }
    return res


async def post_contact_submissions(
    db: Session, raw_data: schemas.PostContactSubmissions
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "submitted_at": submitted_at,
    }
    new_contact_submissions = models.ContactSubmissions(**record_to_be_added)
    db.add(new_contact_submissions)
    db.commit()
    db.refresh(new_contact_submissions)
    contact_submissions_inserted_record = new_contact_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_inserted_record": contact_submissions_inserted_record
        },
    }
    return res


async def get_contact_submissions_id(db: Session, id: int):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    contact_submissions_one = query.first()

    contact_submissions_one = (
        (
            contact_submissions_one.to_dict()
            if hasattr(contact_submissions_one, "to_dict")
            else vars(contact_submissions_one)
        )
        if contact_submissions_one
        else contact_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_one": contact_submissions_one},
    }
    return res


async def put_contact_submissions_id(
    db: Session, raw_data: schemas.PutContactSubmissionsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))
    contact_submissions_edited_record = query.first()

    if contact_submissions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "message": message,
            "subject": subject,
            "submitted_at": submitted_at,
        }.items():
            setattr(contact_submissions_edited_record, key, value)

        db.commit()
        db.refresh(contact_submissions_edited_record)

        contact_submissions_edited_record = (
            contact_submissions_edited_record.to_dict()
            if hasattr(contact_submissions_edited_record, "to_dict")
            else vars(contact_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_edited_record": contact_submissions_edited_record
        },
    }
    return res


async def delete_contact_submissions_id(db: Session, id: int):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contact_submissions_deleted = record_to_delete.to_dict()
    else:
        contact_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_deleted": contact_submissions_deleted},
    }
    return res

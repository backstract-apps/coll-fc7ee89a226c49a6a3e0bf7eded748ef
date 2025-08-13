from sqlalchemy.orm import Session, aliased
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


async def delete_delete_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        test = record_to_delete.to_dict()
    else:
        test = record_to_delete
    res = {"status": 200, "message": "deleted", "value": {"test": test}}
    return res


async def get_get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    get_records = query.first()

    get_records = (
        (
            get_records.to_dict()
            if hasattr(get_records, "to_dict")
            else vars(get_records)
        )
        if get_records
        else get_records
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "value": {"cxxcvbx": get_records},
    }
    return res


async def put_update(db: Session, raw_data: schemas.PutUpdate):
    username: str = raw_data.username

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.username == username))
    atyguhjljk = query.first()

    if atyguhjljk:
        for key, value in {"username": username}.items():
            setattr(atyguhjljk, key, value)

        db.commit()
        db.refresh(atyguhjljk)

        atyguhjljk = (
            atyguhjljk.to_dict() if hasattr(atyguhjljk, "to_dict") else vars(atyguhjljk)
        )
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "value": {},
    }
    return res


async def get_test(db: Session):

    headers = {}
    headers["Authorization"] = (
        "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaGl2YW0uc3JpdmFzdGF2YUBub3Zvc3RhY2suY29tIiwgInVzZXJfaWQiOiAiMWIzZGE5MTY3Y2YzNGRkYzlhYWU1ZGExMzViNjQxYTIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiU2hpdmFtMTEyMzQiLCAic2lnbnVwX3F1ZXN0aW9uIjogMywgImV4cCI6IDM1MTA4NDI1NjAuMjA4OTE2NywgImV4cGlyeV90aW1lIjogMzUxMDg0MjU2MH0PukqHM_lZ7vTY0ow2_21NNlf4mOcW96COqTyYE499Qo-6F26i22MS4QMN1sqsNPfNj_BLwQGpAkbXyzq7UkUB"
    )
    payload = {}
    apiResponse = requests.get(
        "https://cc1fbde45ead-in-south-01.backstract.io/sigma/api/v1/workspace/list",
        headers=headers,
        json=payload if "params" == "raw" else None,
    )
    bmnljk = apiResponse.json() if "dict" in ["dict", "list"] else apiResponse.text
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "value": {"ghkhkjhj": bmnljk},
    }
    return res


async def post_users_create(db: Session, raw_data: schemas.PostUsersCreate):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"email": email, "password": password, "username": username}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    add_a_record = new_users.to_dict()

    try:
        fruits = ["apple", "banana", "cherry"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # Add element to the list 'fruits'
    fruits.insert(0, username)

    try:
        person = {"name": "Alice", "age": 30, "city": "New York"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    username = person.get("name")
    res = {
        "status": 201,
        "message": "succesfull",
        "value": {
            "test": add_a_record,
            "htfhfjg": username,
            "sgfhchb": person,
            "testfhcgh": fruits,
        },
        "value1": fruits,
        "value2": username,
    }
    return res


async def get_get_users(db: Session):

    query = db.query(models.Users)

    get_all_records = query.all()
    get_all_records = (
        [new_data.to_dict() for new_data in get_all_records]
        if get_all_records
        else get_all_records
    )
    res = {
        "status": 200,
        "message": "he request has been successfully procTesse",
        "value": {"get": get_all_records},
        "value1": None,
        "value2": None,
    }
    return res

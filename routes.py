from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.delete('/delete/id')
async def delete_delete_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_delete_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/get/users/id')
async def get_get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/update')
async def put_update(raw_data: schemas.PutUpdate, db: Session = Depends(get_db)):
    try:
        return await service.put_update(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/test')
async def get_test(db: Session = Depends(get_db)):
    try:
        return await service.get_test(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/create')
async def post_users_create(raw_data: schemas.PostUsersCreate, db: Session = Depends(get_db)):
    try:
        return await service.post_users_create(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/get/users')
async def get_get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))


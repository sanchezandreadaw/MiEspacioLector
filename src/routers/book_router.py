from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import uuid

from src.db import get_async_session, User
from src.models.users import current_active_user
from src.models.book_schemas import BookCreate, BookUpdate, BookRead
from src.service.user_service import get_feed, create_book, update_book, delete_book

router = APIRouter(
    prefix="/books",
    tags=["books"]
)


@router.get("/", response_model=List[BookRead])
async def list_books(
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
):
    return await get_feed(session, user)


@router.post("/", response_model=BookRead)
async def create_book_endpoint(
    book_data: BookCreate,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
):
    return await create_book(book_data, session, user)



@router.put("/{book_id}", response_model=BookRead)
async def update_book_endpoint(
    book_id: uuid.UUID,
    book_data: BookUpdate,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
):
    return await update_book(book_id, book_data, session, user)


@router.delete("/{book_id}", status_code=204)
async def delete_book_endpoint(
    book_id: uuid.UUID,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
):
    await delete_book(book_id, session, user)

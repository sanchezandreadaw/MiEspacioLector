import uuid
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from src.db import User, Book
from src.models.book_schemas import BookUpdate, BookCreate

async def get_feed(session: AsyncSession, user: User) -> List[Book]:
    stmt = select(Book).where(Book.user_id == user.id).order_by(Book.init_date.desc())
    result = await session.execute(stmt)
    books = list(result.scalars().all())
    return books

async def create_book(book_data: BookCreate, session: AsyncSession,user: User) -> Book:
    book = Book(
        title=book_data.title,
        author=book_data.author,
        genre = book_data.genre,
        init_date=book_data.init_date,
        finish_date=book_data.finish_date,
        user_id=user.id
    )
    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book


async def update_book(book_id: uuid.UUID, book_data: BookUpdate, session: AsyncSession, user: User) -> Book:
    result = await session.execute(
        select(Book).where(Book.id == book_id, Book.user_id == user.id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    for field, value in book_data.model_dump(exclude_unset=True).items():
        setattr(book, field, value)

    await session.commit()
    await session.refresh(book)
    return book


async def delete_book(book_id: uuid.UUID, session: AsyncSession, user: User) -> None:
    result = await session.execute(
        select(Book).where(Book.id == book_id, Book.user_id == user.id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    await session.delete(book)
    await session.commit()

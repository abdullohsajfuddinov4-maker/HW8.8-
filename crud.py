from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

import models
import schema


async def create_category(db: AsyncSession, category: schema.BookCategoryCreate):
    db_category = models.BookCategory(name=category.name)
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return db_category


async def get_categories(db: AsyncSession):
    result = await db.execute(select(models.BookCategory))
    return list(result.scalars().all())


async def get_category(db: AsyncSession, category_id: int):
    result = await db.execute(
        select(models.BookCategory).where(models.BookCategory.id == category_id)
    )
    return result.scalars().first()


async def update_category(
    db: AsyncSession, category_id: int, category: schema.BookCategoryUpdate
):
    db_category = await get_category(db, category_id)
    if not db_category:
        return None
    db_category.name = category.name
    await db.commit()
    await db.refresh(db_category)
    return db_category


async def delete_category(db: AsyncSession, category_id: int):
    db_category = await get_category(db, category_id)
    if not db_category:
        return False
    await db.delete(db_category)
    await db.commit()
    return True


async def create_book(db: AsyncSession, book: schema.BookCreate, user_id: int):
    db_book = models.Book(
        user_id=user_id,
        category_id=book.category_id,
        name=book.name,
        description=book.description,
        price=book.price,
    )
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book, attribute_names=["category"])
    return db_book


async def get_books(db: AsyncSession):
    result = await db.execute(
        select(models.Book).options(selectinload(models.Book.category))
    )
    return list(result.scalars().all())


async def get_book(db: AsyncSession, book_id: int):
    result = await db.execute(
        select(models.Book)
        .options(selectinload(models.Book.category))
        .where(models.Book.id == book_id)
    )
    return result.scalars().first()


async def update_book(
    db: AsyncSession, book_id: int, book: schema.BookUpdate, user_id: int
):
    db_book = await get_book(db, book_id)
    if not db_book or db_book.user_id != user_id:
        return None

    db_book.category_id = book.category_id
    db_book.name = book.name
    db_book.description = book.description
    db_book.price = book.price

    await db.commit()
    await db.refresh(db_book, attribute_names=["category"])
    return db_book


async def delete_book(db: AsyncSession, book_id: int, user_id: int):
    db_book = await get_book(db, book_id)
    if not db_book or db_book.user_id != user_id:
        return False

    await db.delete(db_book)
    await db.commit()
    return True

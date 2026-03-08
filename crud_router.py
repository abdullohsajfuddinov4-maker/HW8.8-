from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

import auth
import crud
import models
import schema
from deps import get_db

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/categories", response_model=schema.BookCategoryOut, status_code=201)
async def create_category(
    category: schema.BookCategoryCreate,
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    try:
        return await crud.create_category(db=db, category=category)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Bunday category allaqachon mavjud")


@router.get("/categories", response_model=list[schema.BookCategoryOut])
async def get_categories(
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    return await crud.get_categories(db=db)


@router.get("/categories/{category_id}", response_model=schema.BookCategoryOut)
async def get_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    db_category = await crud.get_category(db=db, category_id=category_id)
    if not db_category:
        raise HTTPException(status_code=404, detail="Category topilmadi")
    return db_category


@router.put("/categories/{category_id}", response_model=schema.BookCategoryOut)
async def update_category(
    category_id: int,
    category: schema.BookCategoryUpdate,
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    try:
        db_category = await crud.update_category(
            db=db, category_id=category_id, category=category
        )
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Bunday category allaqachon mavjud")
    if not db_category:
        raise HTTPException(status_code=404, detail="Category topilmadi")
    return db_category


@router.delete("/categories/{category_id}")
async def delete_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    try:
        is_deleted = await crud.delete_category(db=db, category_id=category_id)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=400, detail="Category ichida kitoblar bor, avval ularni o'chiring"
        )
    if not is_deleted:
        raise HTTPException(status_code=404, detail="Category topilmadi")
    return {"message": "Category o'chirildi"}


@router.post("/", response_model=schema.BookOut)
async def create_book(
    book: schema.BookCreate,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    category = await crud.get_category(db=db, category_id=book.category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category topilmadi")
    return await crud.create_book(db=db, book=book, user_id=current_user.id)


@router.get("/", response_model=list[schema.BookOut])
async def get_books(
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    return await crud.get_books(db=db)


@router.get("/{book_id}", response_model=schema.BookOut)
async def get_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(auth.get_current_user),
):
    db_book = await crud.get_book(db=db, book_id=book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book topilmadi")
    return db_book


@router.put("/{book_id}", response_model=schema.BookOut)
async def update_book(
    book_id: int,
    book: schema.BookUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    category = await crud.get_category(db=db, category_id=book.category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category topilmadi")
    db_book = await crud.update_book(
        db=db, book_id=book_id, book=book, user_id=current_user.id
    )
    if not db_book:
        raise HTTPException(status_code=404, detail="Book topilmadi yoki sizga tegishli emas")
    return db_book


@router.delete("/{book_id}")
async def delete_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    is_deleted = await crud.delete_book(db=db, book_id=book_id, user_id=current_user.id)
    if not is_deleted:
        raise HTTPException(status_code=404, detail="Book topilmadi yoki sizga tegishli emas")
    return {"message": "Book o'chirildi"}

from pydantic import BaseModel, ConfigDict, Field


class BookCategoryBase(BaseModel):
    name: str = Field(min_length=2, max_length=50)


class BookCategoryCreate(BookCategoryBase):
    pass


class BookCategoryUpdate(BookCategoryBase):
    pass


class BookCategoryOut(BookCategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class BookBase(BaseModel):
    name: str
    description: str | None = None
    price: int
    category_id: int


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookOut(BookBase):
    id: int
    user_id: int
    category: BookCategoryOut
    model_config = ConfigDict(from_attributes=True)


class SignUpSchema(BaseModel):
    name: str = Field(max_length=24, min_length=2)
    age: int = Field(ge=1, le=120)
    username: str = Field(max_length=13, min_length=5)
    email: str = Field(min_length=8, max_length=64)
    password: str = Field(max_length=64, min_length=4)


class SignUpOut(BaseModel):
    id: int
    name: str
    age: int | None = None
    username: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class LoginSchema(BaseModel):
    username_or_email: str
    password: str


class TokenSchema(BaseModel):
    access_token: str
    token_type: str

from typing import List, Optional

from sqlmodel import JSON, SQLModel, Field, Column


class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    image: str
    description: str
    # будем хранить список тегов как JSON в одной колонке
    tags: List[str] = Field(sa_column=Column(JSON))
    location: str

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "FastAPI Book Launch",
                "image": "https://linktomyimage.com/image.png",
                "description": (
                    "We will be discussing the contents of the FastAPI "
                    "book in this event. Ensure to come with your own "
                    "copy to win gifts!"
                ),
                "tags": ["python", "fastapi", "book", "launch"],
                "location": "Google Meet",
            }
        }


class EventUpdate(SQLModel):
    # все поля опциональные, чтобы можно было частично обновлять
    title: Optional[str] = None
    image: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    location: Optional[str] = None

    class Config:
        schema_extra = {
            "example": {
                "title": "FastAPI Book Launch",
                "image": "https://linktomyimage.com/image.png",
                "description": (
                    "We will be discussing the contents of the FastAPI "
                    "book in this event. Ensure to come with your own "
                    "copy to win gifts!"
                ),
                "tags": ["python", "fastapi", "book", "launch"],
                "location": "Google Meet",
            }
        }

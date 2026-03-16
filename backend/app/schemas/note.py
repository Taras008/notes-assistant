from pydantic import BaseModel, Field

class NoteBase(BaseModel):
    title:str
    content:str

class NoteCreate(NoteBase):
    pass

class NoteUpdate(NoteBase):
    tiitle:str | None = Field(default=None, max_lenght=200)

class NoteRead(NoteBase):
    id:int
    
    class Config:
        from_attributes = True
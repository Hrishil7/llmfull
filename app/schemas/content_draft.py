from pydantic import BaseModel

class ContentDraftBase(BaseModel):
    title: str
    content: str

class ContentDraftCreate(ContentDraftBase):
    pass

class ContentDraft(ContentDraftBase):
    id: int
    owner_id: int
    feed_id: int

    model_config = {"from_attributes": True}

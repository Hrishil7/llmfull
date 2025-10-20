from pydantic import BaseModel

class RssFeedBase(BaseModel):
    url: str

class RssFeedCreate(RssFeedBase):
    pass

class RssFeed(RssFeedBase):
    id: int
    owner_id: int

    model_config = {"from_attributes": True}

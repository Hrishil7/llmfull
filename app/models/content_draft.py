from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.core.database import Base

class ContentDraft(Base):
    __tablename__ = "content_drafts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    owner_id = Column(Integer, ForeignKey("users.id"))
    feed_id = Column(Integer, ForeignKey("rss_feeds.id"))

    owner = relationship("User", back_populates="drafts")
    feed = relationship("RssFeed", back_populates="drafts")

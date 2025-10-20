from sqlalchemy.orm import Session
from app.models.content_draft import ContentDraft
from app.schemas.content_draft import ContentDraftCreate
from app.models.user import User
from app.models.rss_feed import RssFeed
from app.services import rss_feed_service, llm_service

async def create_draft_from_feed(db: Session, feed: RssFeed, user: User):
    title, text_content = rss_feed_service.crawl_rss_feed(feed.url)
    if not text_content:
        return None
    draft_content = await llm_service.generate_draft_from_text(text_content)
    draft = ContentDraftCreate(title=title, content=draft_content)
    return create_draft(db=db, draft=draft, user=user, feed_id=feed.id)

def create_draft(db: Session, draft: ContentDraftCreate, user: User, feed_id: int):
    db_draft = ContentDraft(title=draft.title, content=draft.content, owner_id=user.id, feed_id=feed_id)
    db.add(db_draft)
    db.commit()
    db.refresh(db_draft)
    return db_draft

def get_drafts_by_user(db: Session, user: User, skip: int = 0, limit: int = 100):
    return db.query(ContentDraft).filter(ContentDraft.owner_id == user.id).offset(skip).limit(limit).all()

def get_draft(db: Session, draft_id: int, user: User):
    return db.query(ContentDraft).filter(ContentDraft.id == draft_id, ContentDraft.owner_id == user.id).first()

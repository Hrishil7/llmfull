from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, get_current_user
from app.schemas.content_draft import ContentDraft
from app.services import draft_service, rss_feed_service
from app.models.user import User

router = APIRouter()

@router.post("/generate/{feed_id}", response_model=ContentDraft)
async def generate_draft(feed_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    feed = rss_feed_service.get_rss_feed(db, feed_id=feed_id, user=current_user)
    if not feed:
        raise HTTPException(status_code=404, detail="Feed not found")
    draft = await draft_service.create_draft_from_feed(db=db, feed=feed, user=current_user)
    if not draft:
        raise HTTPException(status_code=500, detail="Failed to generate draft")
    return draft

@router.get("/", response_model=List[ContentDraft])
def read_drafts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    drafts = draft_service.get_drafts_by_user(db, user=current_user, skip=skip, limit=limit)
    return drafts

@router.get("/{draft_id}", response_model=ContentDraft)
def read_draft(draft_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_draft = draft_service.get_draft(db, draft_id=draft_id, user=current_user)
    if db_draft is None:
        raise HTTPException(status_code=404, detail="Draft not found")
    return db_draft

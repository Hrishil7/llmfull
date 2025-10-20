from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, get_current_user
from app.schemas.rss_feed import RssFeed, RssFeedCreate
from app.services import rss_feed_service
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=RssFeed)
def create_feed(feed: RssFeedCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return rss_feed_service.create_rss_feed(db=db, feed=feed, user=current_user)

@router.get("/", response_model=List[RssFeed])
def read_feeds(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    feeds = rss_feed_service.get_rss_feeds_by_user(db, user=current_user, skip=skip, limit=limit)
    return feeds

@router.get("/{feed_id}", response_model=RssFeed)
def read_feed(feed_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_feed = rss_feed_service.get_rss_feed(db, feed_id=feed_id, user=current_user)
    if db_feed is None:
        raise HTTPException(status_code=404, detail="Feed not found")
    return db_feed

@router.delete("/{feed_id}", response_model=RssFeed)
def delete_feed(feed_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_feed = rss_feed_service.delete_rss_feed(db, feed_id=feed_id, user=current_user)
    if db_feed is None:
        raise HTTPException(status_code=404, detail="Feed not found")
    return db_feed

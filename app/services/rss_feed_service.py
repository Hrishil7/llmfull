from sqlalchemy.orm import Session
from app.models.rss_feed import RssFeed
from app.schemas.rss_feed import RssFeedCreate
from app.models.user import User

def create_rss_feed(db: Session, feed: RssFeedCreate, user: User):
    db_feed = RssFeed(url=feed.url, owner_id=user.id)
    db.add(db_feed)
    db.commit()
    db.refresh(db_feed)
    return db_feed

def get_rss_feeds_by_user(db: Session, user: User, skip: int = 0, limit: int = 100):
    return db.query(RssFeed).filter(RssFeed.owner_id == user.id).offset(skip).limit(limit).all()

def get_rss_feed(db: Session, feed_id: int, user: User):
    return db.query(RssFeed).filter(RssFeed.id == feed_id, RssFeed.owner_id == user.id).first()

def delete_rss_feed(db: Session, feed_id: int, user: User):
    db_feed = db.query(RssFeed).filter(RssFeed.id == feed_id, RssFeed.owner_id == user.id).first()
    if db_feed:
        db.delete(db_feed)
        db.commit()
    return db_feed

import feedparser
from bs4 import BeautifulSoup

def crawl_rss_feed(feed_url: str):
    feed = feedparser.parse(feed_url)
    if not feed.entries:
        return None, None
    latest_entry = feed.entries[0]
    title = latest_entry.title
    content = latest_entry.summary
    soup = BeautifulSoup(content, 'html.parser')
    text_content = soup.get_text()
    return title, text_content

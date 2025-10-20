from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.deps import get_db, get_current_user
from app.services import draft_service, email_service
from app.models.user import User

router = APIRouter()

@router.post("/send/{draft_id}")
def send_draft(draft_id: int, to_email: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    draft = draft_service.get_draft(db, draft_id=draft_id, user=current_user)
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")

    response = email_service.send_draft_email(to_email=to_email, subject=draft.title, content=draft.content)
    if not response or response.status_code >= 400:
        raise HTTPException(status_code=500, detail="Failed to send email")

    return {"message": "Email sent successfully"}

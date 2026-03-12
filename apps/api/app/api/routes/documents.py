from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.encryption import encrypt_document_key
from app.core.enums import Role
from app.core.security import get_current_user
from app.db.deps import get_db
from app.integrations.storage import create_presigned_get, create_presigned_put
from app.models import Document
from app.schemas.api import DocumentConfirmIn, DocumentUploadRequestIn

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/upload-url")
def document_upload_url(payload: DocumentUploadRequestIn, current=Depends(get_current_user)):
    allowed_types = {"application/pdf", "image/jpeg", "image/png"}
    settings = get_settings()
    if payload.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Invalid document type")
    if payload.file_size > settings.max_upload_bytes:
        raise HTTPException(status_code=400, detail="File too large")

    url, key = create_presigned_put(payload.file_name, payload.content_type, prefix="documents")
    return {"upload_url": url, "object_key": key}


@router.post("/confirm")
def confirm_document(payload: DocumentConfirmIn, current=Depends(get_current_user), db: Session = Depends(get_db)):
    settings = get_settings()
    envelope = encrypt_document_key(payload.file_url.encode())
    doc = Document(
        user_id=current["id"],
        document_type=payload.document_type,
        file_url=payload.file_url,
        encrypted=True,
        envelope_nonce=envelope["nonce_b64"],
        envelope_ciphertext=envelope["ciphertext_b64"],
        delete_after=datetime.now(timezone.utc) + timedelta(days=settings.document_retention_days),
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return {"id": str(doc.id), "delete_after": doc.delete_after}


@router.get("/{document_id}")
def get_document(document_id: str, current=Depends(get_current_user), db: Session = Depends(get_db)):
    doc = db.get(Document, document_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    if str(doc.user_id) != current["id"] and current["role"] != Role.ADMIN.value:
        raise HTTPException(status_code=403, detail="Forbidden")
    return {"download_url": create_presigned_get(doc.file_url)}

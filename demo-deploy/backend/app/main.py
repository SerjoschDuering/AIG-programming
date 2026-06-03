"""The backend = a small API.

  /health        alive?
  /items         save & load notes (the memory)
  /secret-check  proof the key lives here, not in the browser

Run: uvicorn app.main:app --reload
"""

import os
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

from .db import get_session, init_db
from .models import Item


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # table ready before first request
    yield


app = FastAPI(title="AIG demo-deploy API", lifespan=lifespan)

# Guest list: who may call this API from a browser. Your frontend URL — never "*".
_origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",") if o.strip()]
app.add_middleware(CORSMiddleware, allow_origins=_origins, allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/secret-check")
def secret_check():
    # Like a hotel saying "yes, there's a safe" — without opening it.
    return {
        "infrared_key_configured": bool(os.getenv("INFRARED_API_KEY", "")),
        "note": "Key stays on the backend. The browser never gets it.",
    }


@app.get("/items")
def list_items(session: Session = Depends(get_session)) -> list[Item]:
    return list(session.exec(select(Item).order_by(Item.id.desc())).all())


@app.post("/items")
def create_item(item: Item, session: Session = Depends(get_session)) -> Item:
    item.id = None  # DB assigns the id
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

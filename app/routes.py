from fastapi import APIRouter, Depends, Header, Request, Form
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from . import schemas, models, database
from typing import Optional

#Initialize templates here too for fragment rendering
templates = Jinja2Templates(directory="app/templates")

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally: 
        db.close()

@router.post("/items/", response_model=schemas.Item)
def create_item(
    request: Request,
    title: str = Form(...),
    description: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    hx_request: Optional[str] = Header(None)
):
    # create Pydantic model from form data
    item = schemas.ItemCreate(title=title, description=description)

    # Convert pydantic schema to SQLalchemy model
    db_item = models.Item(**item.model_dump(), owner_id=1)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    # If request comes from HTMX, return a HTML fragment
    if hx_request:
        return templates.TemplateResponse(
            request=request, 
            name="item_row.html",
            context={"item": db_item}
            )
    
    return db_item

@router.get("/items/", response_model=list[schemas.Item])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items
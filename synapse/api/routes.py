from fastapi import APIRouter

router = APIRouter()

@router.post("/remember")
def remember():
    return {"status": "remember endpoint"}

@router.post("/recall")
def recall():
    return {"status": "recall endpoint"}

@router.post("/search")
def search():
    return {"status": "search endpoint"}

@router.delete("/forget")
def forget():
    return {"status": "forget endpoint"}
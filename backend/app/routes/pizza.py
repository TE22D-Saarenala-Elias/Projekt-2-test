# ...existing code...
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from typing import Dict, Any, List
from datetime import datetime
from bson import ObjectId
from ..database.db import collection
import traceback

router = APIRouter(prefix="/api")


def _serialize_value(v):
    # convert ObjectId and datetime to JSON-friendly types; recurse for lists/dicts
    if isinstance(v, ObjectId):
        return str(v)
    if isinstance(v, datetime):
        return v.isoformat()
    if isinstance(v, dict):
        return {k: _serialize_value(val) for k, val in v.items()}
    if isinstance(v, list):
        return [_serialize_value(i) for i in v]
    return v


def serialize_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    return {k: _serialize_value(v) for k, v in doc.items()}


@router.post("/data")
def receive_data(payload: Dict[str, Any]):
    """
    Receive JSON like {"temperature": 23.7, "humidity": 58}
    Adds a UTC timestamp and inserts into MongoDB. Returns the inserted_id (string).
    """
    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Invalid payload")
    try:
        doc = payload.copy()
        doc["timestamp"] = datetime.utcnow()
        result = collection.insert_one(doc)
        inserted_id = str(result.inserted_id)
        return JSONResponse(content={"inserted_id": inserted_id})
    except Exception:
        # log server-side traceback and return a safe JSON error response
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


@router.get("/data", response_model=List[Dict[str, Any]])
def list_data(limit: int = 50):
    """
    Return recent documents (most recent first). Converts ObjectId and timestamp to strings.
    """
    cursor = collection.find().sort("timestamp", -1).limit(limit)
    docs = []
    for d in cursor:
        docs.append(serialize_doc(d))
    return docs
# ...existing code...
from fastapi import APIRouter, Depends, HTTPException, status
from database import RESOURCES
from dependencies import get_current_user, require_admin
from schemas import ResourceCreate, ResourcePublish

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("")
def get_resources(current_user: dict = Depends(get_current_user)):
    if current_user["role"] == "admin":
        return list(RESOURCES.values())
    return [r for r in RESOURCES.values() if r["is_published"]]

@router.get("/{resource_id}")
def get_resource_detail(resource_id: int, current_user: dict = Depends(get_current_user)):
    resource = RESOURCES.get(resource_id)
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")

    if current_user["role"] != "admin" and not resource["is_published"]:
        raise HTTPException(status_code=404, detail="Resource not found")

    return resource

@router.post("", status_code=status.HTTP_201_CREATED)
def create_resource(data: ResourceCreate, current_user: dict = Depends(require_admin)):
    new_id = max(RESOURCES.keys(), default=0) + 1
    new_resource = {
        "id": new_id,
        "title": data.title,
        "description": data.description,
        "url": data.url,
        "is_published": data.is_published,
        "created_by": current_user["username"],
    }
    RESOURCES[new_id] = new_resource
    return new_resource

@router.patch("/{resource_id}/publish")
def publish_resource(resource_id: int, data: ResourcePublish, current_user: dict = Depends(require_admin)):
    resource = RESOURCES.get(resource_id)
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")

    resource["is_published"] = data.is_published
    return resource

@router.delete("/{resource_id}")
def delete_resource(resource_id: int, current_user: dict = Depends(require_admin)):
    if resource_id not in RESOURCES:
        raise HTTPException(status_code=404, detail="Resource not found")

    del RESOURCES[resource_id]
    return {"message": "Resource deleted successfully"}
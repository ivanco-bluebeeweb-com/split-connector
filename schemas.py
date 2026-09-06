"""Pydantic schemas for Split Connector."""
from __future__ import annotations
from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field

class NoParams(BaseModel):
    """Empty parameters model."""
    pass

class ConnectParams(BaseModel):
    label: str = Field(default="", description="Friendly connection label, e.g. Primary Split.")
    admin_api_key: str = Field(description="Split Admin API Key.")
    base_url: str = Field(default="https://api.split.io/internal/api/v2", description="Split API base URL.")

class ConnectionIdParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier (empty uses active connection).")

class ConnectionRecord(BaseModel):
    id: str
    label: str
    masked_key: str
    base_url: str
    is_active: bool

class ConnectionList(BaseModel):
    connections: list[ConnectionRecord]
    total: int

class DeleteResult(BaseModel):
    success: bool
    message: str

class SplitRecord(BaseModel):
    id: str
    name: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[str] = None
    raw: Dict[str, Any] = Field(default_factory=dict)

class SplitList(BaseModel):
    splits: list[SplitRecord]
    total: int

class ListSplitParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")
    limit: int = Field(default=20, ge=1, le=100, description="Max records to return.")

class GetSplitParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")
    split_id: str = Field(description="Split Split ID.")

class AuditHealthReport(BaseModel):
    healthy: bool
    total_splits: int
    details: Dict[str, Any] = Field(default_factory=dict)
    summary: str

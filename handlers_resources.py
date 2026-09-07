"""Resource handlers for Split Connector."""
from __future__ import annotations
from typing import Any
from imperal_sdk import ActionResult
from app import chat
from schemas import (
    ListSplitParams, GetSplitParams,
    SplitRecord, SplitList, AuditHealthReport, ConnectionIdParams
)
from handlers_connection import resolve_client

@chat.function("list_splits", "List splits in Split.", action_type="read", chain_callable=True, event="split-connector.list_splits", effects=["read:splits"], data_model=SplitList)
async def list_splits(ctx, params: ListSplitParams) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        raw_items = await client.list_splits(limit=params.limit)
        items = []
        for r in raw_items:
            rid = str(r.get("id") or r.get("key") or r.get("uuid") or "unknown")
            rname = r.get("name") or r.get("title") or r.get("label") or rid
            items.append({"id": rid, "name": rname, "status": r.get("status"), "created_at": r.get("createdAt") or r.get("created_at"), "raw": r})
        return ActionResult.success({"splits": items, "total": len(items)}, summary=f"Found {len(items)} splits.")
    except Exception as e:
        return ActionResult.error(f"Error listing splits: {e}")

@chat.function("get_split", "Get details of one Split in Split.", action_type="read", chain_callable=True, event="split-connector.get_split", effects=["read:split"], data_model=SplitRecord)
async def get_split(ctx, params: GetSplitParams) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        r = await client.get_split(params.split_id)
        rid = str(r.get("id") or params.split_id)
        rname = r.get("name") or r.get("title") or rid
        return ActionResult.success({"id": rid, "name": rname, "status": r.get("status"), "created_at": r.get("createdAt") or r.get("created_at"), "raw": r}, summary=f"Retrieved Split {rid}.")
    except Exception as e:
        return ActionResult.error(f"Error retrieving Split: {e}")

@chat.function("audit_split_health", "Audit health of Split splits and connectivity.", action_type="read", chain_callable=True, event="split-connector.audit_split_health", effects=["read:audit"], data_model=AuditHealthReport)
async def audit_split_health(ctx, params: ConnectionIdParams) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        items = await client.list_splits(limit=50)
        return ActionResult.success({
            "healthy": True,
            "total_splits": len(items),
            "details": {"sample_count": len(items)},
            "summary": f"Split healthy. Sampled {len(items)} splits."
        }, summary=f"Split health check passed with {len(items)} splits.")
    except Exception as e:
        return ActionResult.error(f"Error auditing Split health: {e}")

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from src.api.dependencies import get_list_alerts_use_case
from src.api.schemas.alerts import AlertItem
from src.application.use_cases.list_alerts import ListAlertsUseCase


router = APIRouter()


@router.get("/alerts", response_model=list[AlertItem])
async def list_alerts_view(
    limit: int | None = Query(default=None, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    use_case: ListAlertsUseCase = Depends(get_list_alerts_use_case),
) -> list[AlertItem]:
    alerts = await use_case.execute(limit=limit, offset=offset)
    return [AlertItem.from_domain(a) for a in alerts]

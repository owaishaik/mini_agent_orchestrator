import asyncio
import random
from typing import Dict, Any

async def cancel_order(order_id: str) -> Dict[str, Any]:
    await asyncio.sleep(0.5)
    # 20% failure rate as per requirements
    if random.random() < 0.2:
        return {"status": "error", "message": f"Order {order_id} failed: Database timeout."}
    return {"status": "success", "message": f"Order {order_id} cancelled."}

async def send_email(email: str, message: str) -> Dict[str, Any]:
    await asyncio.sleep(1.0)
    return {"status": "success", "message": f"Sent to {email}"}

# Registry for the orchestrator to look up functions
TOOL_REGISTRY = {
    "cancel_order": cancel_order,
    "send_email": send_email
}
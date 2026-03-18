from app.core.tools import TOOL_REGISTRY
from app.schema import OrchestratorResponse, ExecutionLog, Plan
import logging

logger = logging.getLogger("agent-orchestrator")

class Orchestrator:
    @staticmethod
    async def run(plan: Plan) -> OrchestratorResponse:
        logs = []
        
        for task in plan.tasks:
            logger.info(f"Executing task: {task.tool_name} with args: {task.arguments}")
            tool = TOOL_REGISTRY.get(task.tool_name)
            
            if not tool:
                logger.error(f"Tool not found: {task.tool_name}")
                logs.append(ExecutionLog(task=task.description, error="Tool not found"))
                continue

            try:
                # Execute the mock tool
                result = await tool(**task.arguments)
                logger.info(f"Task {task.tool_name} completed successfully")
                logs.append(ExecutionLog(task=task.description, result=result))

                # Guardrail: Stop if a tool reports a logical error
                if result.get("status") == "error":
                    logger.error(f"Task {task.tool_name} failed: {result}")
                    return OrchestratorResponse(
                        status="failed",
                        reason=f"Step failed: {task.description}",
                        logs=logs
                    )

            except Exception as e:
                logger.error(f"Task {task.tool_name} crashed: {e}")
                logs.append(ExecutionLog(task=task.description, error=str(e)))
                return OrchestratorResponse(status="error", reason="System crash", logs=logs)

        return OrchestratorResponse(status="completed", logs=logs)
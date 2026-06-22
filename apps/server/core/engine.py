import asyncio
from typing import List, Callable, Any, Dict

class ParallelExecutionEngine:
    def __init__(self):
        pass

    async def execute_concurrently(self, tasks: List[Callable]) -> List[Any]:
        """
        Executes a list of async functions concurrently and returns results.
        """
        return await asyncio.gather(*(task() for task in tasks))

    async def run_agent_tasks(self, agents_with_tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        agents_with_tasks: [{'agent': agent_obj, 'task': 'task_str', 'context': {}}]
        """
        async def wrapped_execute(item):
            agent = item['agent']
            task = item['task']
            context = item.get('context', {})
            return {
                'agent_name': agent.name,
                'result': await agent.execute(task, context)
            }

        results = await asyncio.gather(*(wrapped_execute(item) for item in agents_with_tasks))
        return {res['agent_name']: res['result'] for res in results}

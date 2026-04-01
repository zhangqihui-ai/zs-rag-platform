import asyncio
from zs_rag_platform.models.chat import select_model
from zs_rag_platform.config.app import config

async def main():
    model = select_model(model_provider="dashscope")
    models = await model.get_models()
    print("Dashscope models:", models)

asyncio.run(main())

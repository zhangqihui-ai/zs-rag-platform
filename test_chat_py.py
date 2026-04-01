import asyncio
import os

from zs_rag_platform.models.chat import OpenAIBase

async def main():
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        print("Please set DASHSCOPE_API_KEY")
        # return # don't return, we try dummy 
    
    # Just try to see what error it gives or if we can use a free/demo api_key
    # We will test with moonshot or deepseek or openai if they have a key

    print("OK")

if __name__ == "__main__":
    asyncio.run(main())
import aiohttp
import asyncio
import os

async def main():
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        print("Please set DASHSCOPE_API_KEY")
        # return
        
        # let's try with dummy key to see if we get 401 but maybe the error shows it or we can't test without a key
        # we can't test dashscope without a key
        
if __name__ == "__main__":
    asyncio.run(main())
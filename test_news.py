import aiohttp
import asyncio

async def send_news():
    url = 'http://localhost:8080/news'
    data = {'message': 'Привет из Python-скрипта!'}
    
    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=data) as response:
            print(f"Статус ответа: {response.status}")
            print(await response.text())

if __name__ == '__main__':
    asyncio.run(send_news())
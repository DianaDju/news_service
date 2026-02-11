import json
from aiohttp import web


websockets = set()

# 1. Обработчик для WebSocket
async def websocket_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    websockets.add(ws)
    print("Клиент подключился")

    try:
        async for msg in ws:
            if msg.type == web.WSMsgType.TEXT:
                if msg.data == 'close':
                    await ws.close()
    finally:
        websockets.remove(ws)
        print("Клиент отключился")

    return ws

# 2. Обработчик для получения новостей (Метод POST)
async def handle_post_news(request):
    try:
        data = await request.json()
        message = data.get('message', 'Пустое сообщение')
        
        # Рассылаем полученную новость всем в WebSocket
        for ws in websockets:
            await ws.send_str(json.dumps({"news": message}))
            
        return web.Response(text="Новость разослана", status=200)
    except Exception as e:
        return web.Response(text=str(e), status=400)


async def health_check(request):
    return web.json_response(
        {"status": "ok", "clients_connected": len(websockets)},
        headers={
            "Access-Control-Allow-Origin": "*", 
        }
    )

# Настройка маршрутов
app = web.Application()
app.add_routes([
    web.get('/ws', websocket_handler),       # Для сокетов
    web.post('/news', handle_post_news),     # Для приема новостей
    web.get('/ping', health_check),          # Для проверки связи
])

if __name__ == '__main__':
    print("Сервер запущен на http://localhost:8080")
    web.run_app(app, port=8080)
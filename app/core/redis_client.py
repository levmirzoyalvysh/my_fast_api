import redis.asyncio as redis

# Глобальный клиент (будет создан один раз)
redis_client: redis.Redis | None = None


async def connect_redis():
    """Создаём клиент при старте приложения."""
    global redis_client
    redis_client = redis.Redis(
        host="redis",  # имя сервиса в compose.yaml
        port=6379,
        db=0,
        decode_responses=True,  # возвращает строки, а не байты
        socket_timeout=5.0,
        max_connections=20,  # пул соединений
    )
    await redis_client.ping()  # проверка связи
    return redis_client


async def disconnect_redis():
    """Закрываем клиент при остановке."""
    global redis_client
    if redis_client:
        await redis_client.aclose()

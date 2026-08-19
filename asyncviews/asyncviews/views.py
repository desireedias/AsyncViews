import asyncio
import httpx
from django.http import HttpResponse, JsonResponse


async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get('https://httpbin.org')
        print(r)

async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())
    return HttpResponse('non-blocking http request')

async def timer_view(request):
    counter = []

    for num in range(1, 6):
        await asyncio.sleep(1)
        counter.append(num)

    return JsonResponse({"counter": counter})
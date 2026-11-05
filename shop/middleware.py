import time


# 9-Hafta, 4-topshiriq: so'rov manzili va bajarilish vaqtini konsolga chiqaruvchi middleware
class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)
        duration_ms = (time.perf_counter() - start) * 1000
        print(f"[RequestTiming] {request.method} {request.path} -> "
              f"{response.status_code} ({duration_ms:.2f} ms)")
        return response

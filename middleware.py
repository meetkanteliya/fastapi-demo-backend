from fastapi import Request

def register_middleware(app):
    @app.middleware("http")
    async def simple_middleware(request: Request, call_next):
        print(f"Incoming request: {request.method} {request.url}")
        response = await call_next(request)
        print("Response sent")
        return response

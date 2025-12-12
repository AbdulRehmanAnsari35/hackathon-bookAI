from fastapi import Request, status
from fastapi.responses import JSONResponse

async def authentication_middleware(request: Request, call_next):
    # This is a simple token-based authentication middleware.
    # In a real application, you would want to use a more robust authentication mechanism.
    if "Authorization" not in request.headers:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Missing Authorization Header"},
        )
    
    # This is a dummy token. In a real application, you would want to validate the token.
    token = request.headers["Authorization"]
    if token != "Bearer dummy_token":
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Invalid Token"},
        )

    response = await call_next(request)
    return response

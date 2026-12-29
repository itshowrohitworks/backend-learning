# Notes for main.py file:
```
from fastapi import FastAPI

app = FastAPI(
    title="Backend Learning API",
    description="Learning backend engineering with FastAPI and PostgreSQL.",
    version="0.1.0"
)

@app.get("/") 
async def home() -> dict[str,str]:
    return {"message":"Welcome to backend learning"}
```
# First line: FastAPI
- fastapi is the Python package. 
- FastAPI is a class provided by that package.
- We import the class so we can create our application.

# Second line: app
- app is an instance of the FastAPI class.
- It represents our API application and holds its configuration and registered routes.

1. title: API name
2. description: API document description
3. version: API version

- We call it app because Uvicorn will use this object to run our application. It is an ASGI application, which means it follows the interface used by asynchronous Python web servers.

# Third line: @app.get("/")
- This is a Python decorator.
- It tells FastAPI:
"When someone sends an HTTP GET request to /, execute the function below."

Let's break that down:
- @app refers to our application.
- .get() registers a GET HTTP method.
- "/" is the URL path.

# Fourth line: the endpoint func:
- async defines an asynchronous function.
- root is the function name.
- -> dict[str, str] is a Python return-type annotation.
- return sends the response data back through FastAPI.
- The dictionary is automatically serialized into JSON.

# How application works:
- Client(Web browser) -- Get/ --> Uvicorn -- ASGI Web Server --> FastAPI application -- Matches get request --> root() func -- Returns a python dictionary --> Json Response.HTTP 200 (Client receives response)

# Run the fastapi app in terminal:
```
uv run uvicorn main:app --reload
```
- uv run	Runs the command inside your project environment
- uvicorn	Starts the ASGI server
- main	Refers to main.py
- app	Refers to the app object inside main.py
- --reload	Automatically reloads when code changes
- server runs at: *http://127.0.0.1:8000*
- Swagger documentation: *http://127.0.0.1:8000/docs* (FastAPI automatically generates interactive API documentation.)
- OpenAPI specification: *http://127.0.0.1:8000/openapi.json* (This returns the machine-readable description of your API.)
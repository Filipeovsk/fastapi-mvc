from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router

# Criar a aplicação FastAPI
app = FastAPI(
    title="FastAPI MVC Boilerplate",
    description="Basic FastAPI project with MVC architecture using uv",
    version="0.1.0",
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir as rotas da aplicação
app.include_router(router)


# Health check endpoint
@app.get("/", tags=["root"])
async def root() -> dict:
    return {"message": "FastAPI MVC API está funcionando!", "status": "healthy"}


# OpenAPI docs info
@app.get("/health", tags=["root"])
async def health() -> dict:
    return {"status": "ok"}
from fastapi import FastAPI
from api.routes.clients_routes import router as clients_router
from api.routes.orders_routes import router as orders_router

app = FastAPI(title="Gerenciamento de Clientes", version="1.0.0")

app.include_router(clients_router)
app.include_router(orders_router)
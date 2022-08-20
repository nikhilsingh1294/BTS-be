import yaml
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware

from db.db_setup import engine
from db.models import ticket as tickets_model
from db.models import user as users_model
from endpoints import tickets, users

with open("app_config.yaml") as config_file:
    config = yaml.safe_load(config_file)

app_config = config.get("app")
app = FastAPI(
    title=app_config.get("title"),
    description=app_config.get("description"),
    version=app_config.get("version"),
)

users_model.Base.metadata.create_all(bind=engine)
tickets_model.Base.metadata.create_all(bind=engine)

app.include_router(tickets.router)
app.include_router(users.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/home", tags=["home"], status_code=status.HTTP_200_OK)
async def home():
    return {"response": "BTS is running"}

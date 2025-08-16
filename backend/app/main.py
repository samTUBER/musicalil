
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.v1 import transfers, oauth, users
import os

app = FastAPI(title='musicalil-backend')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(transfers.router, prefix='/api/v1/transfers', tags=['transfers'])
app.include_router(oauth.router, prefix='/api/v1/oauth', tags=['oauth'])
app.include_router(users.router, prefix='/api/v1/users', tags=['users'])

@app.get('/health')
async def health():
    return {'status': 'ok'}

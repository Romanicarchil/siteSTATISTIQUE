from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime
from bson import ObjectId


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(title="Portfolio DataScience QC API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Helper function to convert ObjectId to string
def object_id_str(obj):
    if "_id" in obj:
        obj["_id"] = str(obj["_id"])
    return obj

# Define Models
class Project(BaseModel):
    id: Optional[str] = None
    title: str
    category: str  # Finance, Santé, Marketing
    description: str
    technologies: List[str]
    image: str
    status: str  # Complété, En cours
    year: str
    featured: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ProjectCreate(BaseModel):
    title: str
    category: str
    description: str
    technologies: List[str]
    image: str
    status: str
    year: str
    featured: bool = False

class Article(BaseModel):
    id: Optional[str] = None
    title: str
    slug: str
    excerpt: str
    content: str
    keywords: List[str]
    category: str
    publish_date: datetime
    author: str
    read_time: str
    image: str
    published: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ArticleCreate(BaseModel):
    title: str
    excerpt: str
    content: str
    keywords: List[str]
    category: str
    author: str
    read_time: str
    image: str
    published: bool = True

class ContactMessage(BaseModel):
    id: Optional[str] = None
    name: str
    email: str
    company: Optional[str] = None
    subject: str
    message: str
    project_type: str
    status: str = "nouveau"  # nouveau, lu, traité
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ContactMessageCreate(BaseModel):
    name: str
    email: str
    company: Optional[str] = None
    subject: str
    message: str
    project_type: str

class Service(BaseModel):
    id: Optional[str] = None
    title: str
    description: str
    icon: str
    features: List[str]
    order: int = 0
    active: bool = True

class ServiceCreate(BaseModel):
    title: str
    description: str
    icon: str
    features: List[str]
    order: int = 0
    active: bool = True

# Root endpoint
@api_router.get("/")
async def root():
    return {"message": "Portfolio DataScience QC API", "status": "running"}

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()

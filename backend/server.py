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

# Projects endpoints
@api_router.get("/projects", response_model=List[Project])
async def get_projects(category: Optional[str] = None, featured: Optional[bool] = None):
    filter_dict = {}
    if category and category != "Tous":
        filter_dict["category"] = category
    if featured is not None:
        filter_dict["featured"] = featured
    
    projects = await db.projects.find(filter_dict).to_list(100)
    return [Project(**object_id_str(project)) for project in projects]

@api_router.get("/projects/{project_id}", response_model=Project)
async def get_project(project_id: str):
    try:
        project = await db.projects.find_one({"_id": ObjectId(project_id)})
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return Project(**object_id_str(project))
    except Exception as e:
        raise HTTPException(status_code=404, detail="Project not found")

@api_router.post("/projects", response_model=Project)
async def create_project(project: ProjectCreate):
    project_dict = project.dict()
    project_dict["created_at"] = datetime.utcnow()
    project_dict["updated_at"] = datetime.utcnow()
    
    result = await db.projects.insert_one(project_dict)
    created_project = await db.projects.find_one({"_id": result.inserted_id})
    return Project(**object_id_str(created_project))

# Articles endpoints  
@api_router.get("/articles", response_model=List[Article])
async def get_articles(category: Optional[str] = None, search: Optional[str] = None, published: bool = True):
    filter_dict = {"published": published}
    if category and category != "Tous":
        filter_dict["category"] = category
    if search:
        filter_dict["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"keywords": {"$in": [search]}},
            {"excerpt": {"$regex": search, "$options": "i"}}
        ]
    
    articles = await db.articles.find(filter_dict).sort("publish_date", -1).to_list(100)
    return [Article(**object_id_str(article)) for article in articles]

@api_router.get("/articles/{slug}", response_model=Article)
async def get_article_by_slug(slug: str):
    article = await db.articles.find_one({"slug": slug, "published": True})
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return Article(**object_id_str(article))

@api_router.post("/articles", response_model=Article)
async def create_article(article: ArticleCreate):
    article_dict = article.dict()
    # Generate slug from title
    slug = article.title.lower().replace(" ", "-").replace("'", "").replace(",", "")
    article_dict["slug"] = slug
    article_dict["publish_date"] = datetime.utcnow()
    article_dict["created_at"] = datetime.utcnow()
    article_dict["updated_at"] = datetime.utcnow()
    
    result = await db.articles.insert_one(article_dict)
    created_article = await db.articles.find_one({"_id": result.inserted_id})
    return Article(**object_id_str(created_article))

# Contact endpoints
@api_router.post("/contact", response_model=ContactMessage)
async def create_contact_message(message: ContactMessageCreate):
    message_dict = message.dict()
    message_dict["status"] = "nouveau"
    message_dict["created_at"] = datetime.utcnow()
    
    result = await db.contact_messages.insert_one(message_dict)
    created_message = await db.contact_messages.find_one({"_id": result.inserted_id})
    return ContactMessage(**object_id_str(created_message))

@api_router.get("/contact", response_model=List[ContactMessage])
async def get_contact_messages(status: Optional[str] = None):
    filter_dict = {}
    if status:
        filter_dict["status"] = status
        
    messages = await db.contact_messages.find(filter_dict).sort("created_at", -1).to_list(100)
    return [ContactMessage(**object_id_str(message)) for message in messages]

# Services endpoints
@api_router.get("/services", response_model=List[Service])
async def get_services(active: bool = True):
    filter_dict = {"active": active} if active else {}
    services = await db.services.find(filter_dict).sort("order", 1).to_list(100)
    return [Service(**object_id_str(service)) for service in services]

@api_router.post("/services", response_model=Service)
async def create_service(service: ServiceCreate):
    service_dict = service.dict()
    result = await db.services.insert_one(service_dict)
    created_service = await db.services.find_one({"_id": result.inserted_id})
    return Service(**object_id_str(created_service))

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

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def seed_data():
    print("🌱 Initializing database with mock data...")
    
    # Clear existing data
    await db.projects.delete_many({})
    await db.articles.delete_many({})
    await db.services.delete_many({})
    
    # Seed Projects
    projects = [
        {
            "title": "Tableau de Bord Financier - Analyse des Risques",
            "category": "Finance",
            "description": "Développement d'un dashboard PowerBI pour l'analyse des risques de crédit avec prédictions basées sur des modèles de machine learning.",
            "technologies": ["PowerBI", "Python", "SQL", "Machine Learning"],
            "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&h=400&fit=crop",
            "status": "Complété",
            "year": "2024",
            "featured": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "title": "Prédiction de la Demande en Santé",
            "category": "Santé",
            "description": "Modèle prédictif pour optimiser la gestion des ressources hospitalières au Québec avec analyse des tendances saisonnières.",
            "technologies": ["R", "PowerBI", "Analyse Statistique", "Prédiction"],
            "image": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1f?w=600&h=400&fit=crop",
            "status": "En cours",
            "year": "2024",
            "featured": False,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "title": "Segmentation Client Marketing",
            "category": "Marketing",
            "description": "Analyse statistique avancée pour la segmentation client et optimisation des campagnes marketing avec ROI mesurable.",
            "technologies": ["PowerBI", "Clustering", "Analyse Comportementale"],
            "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=600&h=400&fit=crop",
            "status": "Complété",
            "year": "2023",
            "featured": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    ]
    
    await db.projects.insert_many(projects)
    print(f"✅ Inserted {len(projects)} projects")
    
    # Seed Articles
    articles = [
        {
            "title": "L'application des méthodes statistiques dans l'analyse financière moderne",
            "slug": "application-methodes-statistiques-analyse-financiere-moderne",
            "excerpt": "Exploration des techniques statistiques avancées pour l'évaluation des risques financiers et la prise de décision d'investissement.",
            "content": "Dans le monde financier d'aujourd'hui, l'application de méthodes statistiques sophistiquées est devenue cruciale pour naviguer dans un environnement de plus en plus complexe et volatile...",
            "keywords": ["statistiques", "finance", "risque", "machine learning"],
            "category": "Finance",
            "publish_date": datetime(2024, 1, 15),
            "author": "Scientifique des Données",
            "read_time": "8 min",
            "image": "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=600&h=400&fit=crop",
            "published": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "title": "Prédictions statistiques dans le secteur de la santé au Québec",
            "slug": "predictions-statistiques-secteur-sante-quebec",
            "excerpt": "Comment utiliser les données de santé publique pour créer des modèles prédictifs efficaces et éthiques.",
            "content": "Le système de santé québécois génère quotidiennement des volumes considérables de données. L'exploitation intelligente de ces informations...",
            "keywords": ["santé publique", "prédiction", "québec", "éthique"],
            "category": "Santé",
            "publish_date": datetime(2024, 1, 10),
            "author": "Scientifique des Données",
            "read_time": "12 min",
            "image": "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=600&h=400&fit=crop",
            "published": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "title": "Optimisation des campagnes marketing par l'analyse statistique",
            "slug": "optimisation-campagnes-marketing-analyse-statistique",
            "excerpt": "Méthodes avancées pour mesurer et optimiser l'efficacité des campagnes marketing grâce aux données.",
            "content": "L'ère du marketing digital a révolutionné la façon dont nous pouvons mesurer et optimiser nos campagnes...",
            "keywords": ["marketing", "optimisation", "ROI", "analyse de données"],
            "category": "Marketing",
            "publish_date": datetime(2024, 1, 5),
            "author": "Scientifique des Données",
            "read_time": "10 min",
            "image": "https://images.unsplash.com/photo-1533750516457-a7f992034fec?w=600&h=400&fit=crop",
            "published": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    ]
    
    await db.articles.insert_many(articles)
    print(f"✅ Inserted {len(articles)} articles")
    
    # Seed Services
    services = [
        {
            "title": "Tableaux de Bord PowerBI",
            "description": "Création de dashboards interactifs et personnalisés pour visualiser vos données et faciliter la prise de décision.",
            "icon": "BarChart3",
            "features": ["Visualisations interactives", "Rapports automatisés", "Intégration multi-sources"],
            "order": 1,
            "active": True
        },
        {
            "title": "Prédictions Financières",
            "description": "Modèles statistiques avancés pour prévoir les tendances financières et optimiser vos investissements.",
            "icon": "TrendingUp",
            "features": ["Modèles prédictifs", "Analyse des risques", "Optimisation de portefeuille"],
            "order": 2,
            "active": True
        },
        {
            "title": "Études Statistiques",
            "description": "Analyses approfondies de vos données avec méthodes statistiques rigoureuses et interprétations expertes.",
            "icon": "Calculator",
            "features": ["Tests statistiques", "Analyses multivariées", "Rapports détaillés"],
            "order": 3,
            "active": True
        },
        {
            "title": "Consultation en Science des Données",
            "description": "Accompagnement personnalisé dans vos projets de science des données, de la conception à la mise en œuvre.",
            "icon": "Users",
            "features": ["Stratégie data", "Formation équipes", "Audit de données"],
            "order": 4,
            "active": True
        }
    ]
    
    await db.services.insert_many(services)
    print(f"✅ Inserted {len(services)} services")
    
    print("🎉 Database seeding completed!")

if __name__ == "__main__":
    asyncio.run(seed_data())
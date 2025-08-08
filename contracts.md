# API Contracts - Portfolio Scientifique des Données

## Vue d'ensemble
Cette application full-stack gère un portfolio professionnel pour un scientifique des données avec:
- Gestion des projets PowerBI et analyses
- Système de blog pour articles scientifiques  
- Formulaires de contact et messages
- Administration du contenu

## Données Mockées à Remplacer
- `mockProjects` dans `/frontend/src/data/mock.js` → API `/api/projects`
- `mockArticles` dans `/frontend/src/data/mock.js` → API `/api/articles` 
- `mockServices` dans `/frontend/src/data/mock.js` → API `/api/services`
- Contact form → API `/api/contact`

## Modèles de Données

### 1. Projects (Projets)
```javascript
{
  _id: ObjectId,
  title: String, // "Tableau de Bord Financier - Analyse des Risques"
  category: String, // "Finance" | "Santé" | "Marketing"
  description: String,
  technologies: [String], // ["PowerBI", "Python", "SQL"]
  image: String, // URL
  status: String, // "Complété" | "En cours"
  year: String,
  featured: Boolean,
  createdAt: Date,
  updatedAt: Date
}
```

### 2. Articles
```javascript
{
  _id: ObjectId,
  title: String,
  slug: String, // URL-friendly title
  excerpt: String,
  content: String, // Full article content
  keywords: [String],
  category: String, // "Finance" | "Santé" | "Marketing"
  publishDate: Date,
  author: String,
  readTime: String, // "8 min"
  image: String, // URL
  published: Boolean,
  createdAt: Date,
  updatedAt: Date
}
```

### 3. Contact Messages
```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  company: String,
  subject: String,
  message: String,
  projectType: String, // "tableau-bord" | "prediction" | "etude-stat" | "consultation" | "autre"
  status: String, // "nouveau" | "lu" | "traité"
  createdAt: Date
}
```

### 4. Services
```javascript
{
  _id: ObjectId,
  title: String,
  description: String,
  icon: String, // Icon name
  features: [String],
  order: Number,
  active: Boolean
}
```

## Endpoints API

### Projects
- `GET /api/projects` - Liste tous les projets (avec filtres optionnels)
- `GET /api/projects/:id` - Détails d'un projet
- `POST /api/projects` - Créer un projet (admin)
- `PUT /api/projects/:id` - Modifier un projet (admin)
- `DELETE /api/projects/:id` - Supprimer un projet (admin)

### Articles
- `GET /api/articles` - Liste des articles publiés (avec recherche/filtres)
- `GET /api/articles/:slug` - Détails d'un article
- `POST /api/articles` - Créer un article (admin)
- `PUT /api/articles/:id` - Modifier un article (admin)
- `DELETE /api/articles/:id` - Supprimer un article (admin)

### Contact
- `POST /api/contact` - Envoyer un message de contact
- `GET /api/contact` - Liste des messages (admin)
- `PUT /api/contact/:id` - Marquer comme lu/traité (admin)

### Services
- `GET /api/services` - Liste des services
- `POST /api/services` - Créer un service (admin)
- `PUT /api/services/:id` - Modifier un service (admin)

## Intégration Frontend/Backend

### Étape 1: Remplacer les mocks
1. Remplacer `import { mockProjects }` par des appels API
2. Remplacer `import { mockArticles }` par des appels API
3. Connecter le formulaire de contact à l'API

### Étape 2: Gestion d'état
- Ajouter loading states pour les appels API
- Ajouter gestion d'erreurs 
- Ajouter pagination pour articles/projets

### Étape 3: Fonctionnalités avancées
- Recherche/filtrage côté serveur
- Upload d'images pour projets
- Interface admin simple (optionnel)

## Priorités de Développement
1. ✅ Modèles MongoDB et endpoints de base
2. ✅ Intégration frontend (remplacer mocks)  
3. ✅ Formulaire de contact fonctionnel
4. ✅ Tests et validation
5. 🔄 Features avancées (recherche, admin, etc.)
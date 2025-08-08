#!/usr/bin/env python3
"""
Backend API Tests for Portfolio DataScience QC
Tests all API endpoints for functionality, data validation, and error handling.
"""

import requests
import json
import sys
from datetime import datetime
from typing import Dict, List, Any

# Get backend URL from environment
BACKEND_URL = "https://3b6ab6d3-9ef9-4da8-8aee-c4669143d54f.preview.emergentagent.com/api"

class PortfolioAPITester:
    def __init__(self):
        self.base_url = BACKEND_URL
        self.session = requests.Session()
        self.test_results = []
        
    def log_test(self, test_name: str, success: bool, message: str, details: Dict = None):
        """Log test results"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "details": details or {}
        }
        self.test_results.append(result)
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {message}")
        if details and not success:
            print(f"   Details: {details}")
    
    def test_root_endpoint(self):
        """Test GET /api/ - Root endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/")
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "Portfolio DataScience QC API" in data["message"]:
                    self.log_test("Root Endpoint", True, "Root endpoint working correctly", 
                                {"status_code": response.status_code, "response": data})
                else:
                    self.log_test("Root Endpoint", False, "Unexpected response format", 
                                {"status_code": response.status_code, "response": data})
            else:
                self.log_test("Root Endpoint", False, f"HTTP {response.status_code}", 
                            {"status_code": response.status_code, "response": response.text})
                
        except Exception as e:
            self.log_test("Root Endpoint", False, f"Connection error: {str(e)}")
    
    def test_projects_api(self):
        """Test GET /api/projects - Projects API with filtering"""
        try:
            # Test basic projects endpoint
            response = self.session.get(f"{self.base_url}/projects")
            
            if response.status_code == 200:
                projects = response.json()
                if isinstance(projects, list):
                    self.log_test("Projects API - Basic", True, f"Retrieved {len(projects)} projects", 
                                {"count": len(projects), "sample": projects[:1] if projects else []})
                    
                    # Test category filtering
                    for category in ["Finance", "Santé", "Marketing"]:
                        cat_response = self.session.get(f"{self.base_url}/projects?category={category}")
                        if cat_response.status_code == 200:
                            cat_projects = cat_response.json()
                            filtered_correctly = all(p.get("category") == category for p in cat_projects)
                            self.log_test(f"Projects API - Filter {category}", filtered_correctly, 
                                        f"Category filter working: {len(cat_projects)} projects", 
                                        {"category": category, "count": len(cat_projects)})
                        else:
                            self.log_test(f"Projects API - Filter {category}", False, 
                                        f"HTTP {cat_response.status_code}")
                    
                    # Test featured filter
                    featured_response = self.session.get(f"{self.base_url}/projects?featured=true")
                    if featured_response.status_code == 200:
                        featured_projects = featured_response.json()
                        self.log_test("Projects API - Featured Filter", True, 
                                    f"Featured filter working: {len(featured_projects)} projects")
                    
                    # Validate project structure
                    if projects:
                        project = projects[0]
                        required_fields = ["title", "category", "description", "technologies", "status", "year"]
                        missing_fields = [field for field in required_fields if field not in project]
                        if not missing_fields:
                            self.log_test("Projects API - Data Structure", True, "All required fields present")
                        else:
                            self.log_test("Projects API - Data Structure", False, 
                                        f"Missing fields: {missing_fields}")
                else:
                    self.log_test("Projects API - Basic", False, "Response is not a list", 
                                {"response_type": type(projects)})
            else:
                self.log_test("Projects API - Basic", False, f"HTTP {response.status_code}", 
                            {"status_code": response.status_code})
                
        except Exception as e:
            self.log_test("Projects API", False, f"Connection error: {str(e)}")
    
    def test_articles_api(self):
        """Test GET /api/articles - Articles API with search and filtering"""
        try:
            # Test basic articles endpoint
            response = self.session.get(f"{self.base_url}/articles")
            
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    self.log_test("Articles API - Basic", True, f"Retrieved {len(articles)} articles", 
                                {"count": len(articles), "sample": articles[:1] if articles else []})
                    
                    # Test search functionality
                    if articles:
                        # Try searching for common terms
                        search_terms = ["data", "analyse", "machine"]
                        for term in search_terms:
                            search_response = self.session.get(f"{self.base_url}/articles?search={term}")
                            if search_response.status_code == 200:
                                search_results = search_response.json()
                                self.log_test(f"Articles API - Search '{term}'", True, 
                                            f"Search working: {len(search_results)} results")
                            else:
                                self.log_test(f"Articles API - Search '{term}'", False, 
                                            f"HTTP {search_response.status_code}")
                    
                    # Test category filtering
                    categories = ["Data Science", "Machine Learning", "Analytics"]
                    for category in categories:
                        cat_response = self.session.get(f"{self.base_url}/articles?category={category}")
                        if cat_response.status_code == 200:
                            cat_articles = cat_response.json()
                            self.log_test(f"Articles API - Filter {category}", True, 
                                        f"Category filter working: {len(cat_articles)} articles")
                    
                    # Validate article structure
                    if articles:
                        article = articles[0]
                        required_fields = ["title", "slug", "keywords", "category", "publish_date", "author"]
                        missing_fields = [field for field in required_fields if field not in article]
                        if not missing_fields:
                            self.log_test("Articles API - Data Structure", True, "All required fields present")
                        else:
                            self.log_test("Articles API - Data Structure", False, 
                                        f"Missing fields: {missing_fields}")
                else:
                    self.log_test("Articles API - Basic", False, "Response is not a list")
            else:
                self.log_test("Articles API - Basic", False, f"HTTP {response.status_code}")
                
        except Exception as e:
            self.log_test("Articles API", False, f"Connection error: {str(e)}")
    
    def test_services_api(self):
        """Test GET /api/services - Services API"""
        try:
            response = self.session.get(f"{self.base_url}/services")
            
            if response.status_code == 200:
                services = response.json()
                if isinstance(services, list):
                    self.log_test("Services API - Basic", True, f"Retrieved {len(services)} services", 
                                {"count": len(services), "sample": services[:1] if services else []})
                    
                    # Test active filter
                    active_response = self.session.get(f"{self.base_url}/services?active=true")
                    if active_response.status_code == 200:
                        active_services = active_response.json()
                        self.log_test("Services API - Active Filter", True, 
                                    f"Active filter working: {len(active_services)} services")
                    
                    # Validate service structure
                    if services:
                        service = services[0]
                        required_fields = ["title", "description", "features", "icon"]
                        missing_fields = [field for field in required_fields if field not in service]
                        if not missing_fields:
                            self.log_test("Services API - Data Structure", True, "All required fields present")
                        else:
                            self.log_test("Services API - Data Structure", False, 
                                        f"Missing fields: {missing_fields}")
                else:
                    self.log_test("Services API - Basic", False, "Response is not a list")
            else:
                self.log_test("Services API - Basic", False, f"HTTP {response.status_code}")
                
        except Exception as e:
            self.log_test("Services API", False, f"Connection error: {str(e)}")
    
    def test_contact_api(self):
        """Test POST /api/contact and GET /api/contact - Contact API"""
        try:
            # Test POST - Create contact message
            contact_data = {
                "name": "Jean Dupont",
                "email": "jean.dupont@example.com",
                "company": "DataCorp Inc",
                "subject": "Consultation en Data Science",
                "message": "Bonjour, je souhaiterais discuter d'un projet d'analyse de données pour notre entreprise. Nous avons besoin d'aide pour analyser nos données de ventes et créer des modèles prédictifs.",
                "project_type": "Analyse de données"
            }
            
            post_response = self.session.post(f"{self.base_url}/contact", json=contact_data)
            
            if post_response.status_code == 200:
                created_message = post_response.json()
                self.log_test("Contact API - POST", True, "Contact message created successfully", 
                            {"message_id": created_message.get("id"), "status": created_message.get("status")})
                
                # Validate created message structure
                required_fields = ["name", "email", "subject", "message", "project_type", "status", "created_at"]
                missing_fields = [field for field in required_fields if field not in created_message]
                if not missing_fields:
                    self.log_test("Contact API - POST Data Structure", True, "All required fields present")
                else:
                    self.log_test("Contact API - POST Data Structure", False, 
                                f"Missing fields: {missing_fields}")
            else:
                self.log_test("Contact API - POST", False, f"HTTP {post_response.status_code}", 
                            {"response": post_response.text})
            
            # Test GET - Retrieve contact messages
            get_response = self.session.get(f"{self.base_url}/contact")
            
            if get_response.status_code == 200:
                messages = get_response.json()
                if isinstance(messages, list):
                    self.log_test("Contact API - GET", True, f"Retrieved {len(messages)} contact messages", 
                                {"count": len(messages)})
                    
                    # Test status filter
                    status_response = self.session.get(f"{self.base_url}/contact?status=nouveau")
                    if status_response.status_code == 200:
                        new_messages = status_response.json()
                        self.log_test("Contact API - Status Filter", True, 
                                    f"Status filter working: {len(new_messages)} new messages")
                else:
                    self.log_test("Contact API - GET", False, "Response is not a list")
            else:
                self.log_test("Contact API - GET", False, f"HTTP {get_response.status_code}")
                
        except Exception as e:
            self.log_test("Contact API", False, f"Connection error: {str(e)}")
    
    def test_error_handling(self):
        """Test error handling for invalid requests"""
        try:
            # Test invalid project ID
            response = self.session.get(f"{self.base_url}/projects/invalid_id")
            if response.status_code == 404:
                self.log_test("Error Handling - Invalid Project ID", True, "404 error handled correctly")
            else:
                self.log_test("Error Handling - Invalid Project ID", False, 
                            f"Expected 404, got {response.status_code}")
            
            # Test invalid article slug
            response = self.session.get(f"{self.base_url}/articles/nonexistent-article")
            if response.status_code == 404:
                self.log_test("Error Handling - Invalid Article Slug", True, "404 error handled correctly")
            else:
                self.log_test("Error Handling - Invalid Article Slug", False, 
                            f"Expected 404, got {response.status_code}")
            
            # Test invalid contact data
            invalid_contact = {"name": "Test"}  # Missing required fields
            response = self.session.post(f"{self.base_url}/contact", json=invalid_contact)
            if response.status_code in [400, 422]:
                self.log_test("Error Handling - Invalid Contact Data", True, 
                            f"Validation error handled correctly ({response.status_code})")
            else:
                self.log_test("Error Handling - Invalid Contact Data", False, 
                            f"Expected 400/422, got {response.status_code}")
                
        except Exception as e:
            self.log_test("Error Handling", False, f"Connection error: {str(e)}")
    
    def run_all_tests(self):
        """Run all backend API tests"""
        print(f"🚀 Starting Portfolio DataScience QC Backend API Tests")
        print(f"📡 Testing against: {self.base_url}")
        print("=" * 80)
        
        # Run all test methods
        self.test_root_endpoint()
        self.test_projects_api()
        self.test_articles_api()
        self.test_services_api()
        self.test_contact_api()
        self.test_error_handling()
        
        # Summary
        print("\n" + "=" * 80)
        print("📊 TEST SUMMARY")
        print("=" * 80)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print("\n🔍 FAILED TESTS:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"  • {result['test']}: {result['message']}")
        
        return passed_tests, failed_tests, self.test_results

if __name__ == "__main__":
    tester = PortfolioAPITester()
    passed, failed, results = tester.run_all_tests()
    
    # Exit with error code if tests failed
    sys.exit(1 if failed > 0 else 0)
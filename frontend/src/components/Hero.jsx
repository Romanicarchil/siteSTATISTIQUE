import React from 'react';
import { Button } from './ui/button';
import { ArrowRight, BarChart3, Brain, TrendingUp } from 'lucide-react';

const Hero = () => {
  return (
    <section id="accueil" className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50 pt-16">
      <div className="container mx-auto px-4 py-20">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Left Content */}
          <div className="space-y-8">
            <div className="space-y-4">
              <div className="inline-flex items-center px-3 py-1 rounded-full bg-blue-100 text-blue-800 text-sm font-medium">
                <Brain className="w-4 h-4 mr-2" />
                Scientifique des Données - Région de Québec
              </div>
              
              <h1 className="text-5xl lg:text-6xl font-bold text-slate-900 leading-tight">
                Transformez vos 
                <span className="text-blue-600"> données</span> en 
                <span className="text-indigo-600"> insights</span> stratégiques
              </h1>
              
              <p className="text-xl text-slate-600 leading-relaxed">
                Expert en méthodes statistiques appliquées à la finance, la santé et le marketing. 
                Je crée des tableaux de bord PowerBI et des modèles prédictifs pour optimiser vos décisions d'affaires.
              </p>
            </div>

            {/* CTA Buttons */}
            <div className="flex flex-col sm:flex-row gap-4">
              <Button 
                size="lg" 
                className="bg-blue-600 hover:bg-blue-700 text-white"
                onClick={() => document.getElementById('services')?.scrollIntoView({ behavior: 'smooth' })}
              >
                Découvrir mes Services
                <ArrowRight className="ml-2 w-4 h-4" />
              </Button>
              <Button 
                size="lg" 
                variant="outline"
                className="border-slate-300 hover:bg-slate-50"
                onClick={() => document.getElementById('projets')?.scrollIntoView({ behavior: 'smooth' })}
              >
                Voir mes Projets
              </Button>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-8 pt-8 border-t border-slate-200">
              <div className="text-center">
                <div className="text-3xl font-bold text-slate-900">3+</div>
                <div className="text-sm text-slate-600">Domaines d'expertise</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-slate-900">50+</div>
                <div className="text-sm text-slate-600">Projets analysés</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-slate-900">95%</div>
                <div className="text-sm text-slate-600">Précision des modèles</div>
              </div>
            </div>
          </div>

          {/* Right Content - Visual */}
          <div className="relative">
            <div className="relative bg-white rounded-2xl shadow-2xl p-8">
              <div className="space-y-6">
                <div className="flex items-center justify-between">
                  <h3 className="text-lg font-semibold text-slate-900">Dashboard Analytics</h3>
                  <div className="flex space-x-2">
                    <div className="w-3 h-3 rounded-full bg-red-400"></div>
                    <div className="w-3 h-3 rounded-full bg-yellow-400"></div>
                    <div className="w-3 h-3 rounded-full bg-green-400"></div>
                  </div>
                </div>
                
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4">
                    <BarChart3 className="w-8 h-8 text-blue-600 mb-2" />
                    <div className="text-2xl font-bold text-blue-700">€2.3M</div>
                    <div className="text-sm text-blue-600">Revenus Analysés</div>
                  </div>
                  
                  <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-lg p-4">
                    <TrendingUp className="w-8 h-8 text-green-600 mb-2" />
                    <div className="text-2xl font-bold text-green-700">+24%</div>
                    <div className="text-sm text-green-600">ROI Amélioré</div>
                  </div>
                </div>
                
                <div className="h-32 bg-gradient-to-r from-blue-200 via-indigo-200 to-purple-200 rounded-lg flex items-end justify-center p-4">
                  <div className="flex space-x-2 items-end">
                    <div className="w-6 bg-blue-500 rounded-t h-16"></div>
                    <div className="w-6 bg-indigo-500 rounded-t h-20"></div>
                    <div className="w-6 bg-purple-500 rounded-t h-12"></div>
                    <div className="w-6 bg-blue-400 rounded-t h-24"></div>
                    <div className="w-6 bg-indigo-400 rounded-t h-18"></div>
                    <div className="w-6 bg-purple-400 rounded-t h-28"></div>
                  </div>
                </div>
              </div>
            </div>
            
            {/* Floating Elements */}
            <div className="absolute -top-6 -left-6 w-12 h-12 bg-yellow-400 rounded-full opacity-80"></div>
            <div className="absolute -bottom-4 -right-4 w-8 h-8 bg-pink-400 rounded-full opacity-60"></div>
            <div className="absolute top-1/2 -right-8 w-6 h-6 bg-green-400 rounded-full opacity-70"></div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero;
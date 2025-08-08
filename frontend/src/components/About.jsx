import React from 'react';
import { Card, CardContent } from './ui/card';
import { Award, MapPin, GraduationCap, Briefcase } from 'lucide-react';

const About = () => {
  const expertise = [
    {
      domain: "Finance",
      description: "Analyse des risques, modélisation financière, prédictions de marché",
      icon: "💰"
    },
    {
      domain: "Santé", 
      description: "Épidémiologie statistique, optimisation des ressources hospitalières",
      icon: "🏥"
    },
    {
      domain: "Marketing",
      description: "Segmentation client, optimisation ROI, analyse comportementale",
      icon: "📊"
    }
  ];

  return (
    <section id="apropos" className="py-20 bg-white">
      <div className="container mx-auto px-4">
        <div className="grid lg:grid-cols-2 gap-12 items-start">
          {/* Left Content */}
          <div className="space-y-6">
            <div className="space-y-4">
              <h2 className="text-4xl font-bold text-slate-900">
                À propos de moi
              </h2>
              <p className="text-lg text-slate-600 leading-relaxed">
                Scientifique des données passionné basé dans la région de Québec, je transforme 
                les données complexes en insights actionnables pour les entreprises de tous secteurs.
              </p>
            </div>

            <div className="space-y-4">
              <p className="text-slate-600">
                Avec une expertise approfondie en méthodes statistiques, je me spécialise dans 
                l'application de techniques d'analyse avancées aux domaines de la finance, 
                de la santé et du marketing. Mon approche combine rigueur scientifique et 
                pragmatisme business pour livrer des solutions data-driven qui génèrent 
                des résultats mesurables.
              </p>
              
              <p className="text-slate-600">
                Je maîtrise PowerBI pour créer des tableaux de bord interactifs, développe 
                des modèles prédictifs robustes et conduis des études statistiques complètes 
                pour éclairer vos décisions stratégiques.
              </p>
            </div>

            {/* Quick Info */}
            <div className="grid grid-cols-2 gap-4 pt-6">
              <div className="flex items-center space-x-3">
                <MapPin className="w-5 h-5 text-blue-600" />
                <span className="text-slate-700">Québec, Canada</span>
              </div>
              <div className="flex items-center space-x-3">
                <Briefcase className="w-5 h-5 text-blue-600" />
                <span className="text-slate-700">5+ ans d'expérience</span>
              </div>
              <div className="flex items-center space-x-3">
                <GraduationCap className="w-5 h-5 text-blue-600" />
                <span className="text-slate-700">M.Sc. Statistiques</span>
              </div>
              <div className="flex items-center space-x-3">
                <Award className="w-5 h-5 text-blue-600" />
                <span className="text-slate-700">Certifié PowerBI</span>
              </div>
            </div>
          </div>

          {/* Right Content - Expertise Cards */}
          <div className="space-y-6">
            <h3 className="text-2xl font-bold text-slate-900 mb-6">
              Domaines d'Expertise
            </h3>
            
            {expertise.map((item, index) => (
              <Card key={index} className="border-slate-200 hover:shadow-lg transition-shadow duration-300">
                <CardContent className="p-6">
                  <div className="flex items-start space-x-4">
                    <div className="text-3xl">{item.icon}</div>
                    <div className="space-y-2">
                      <h4 className="text-xl font-semibold text-slate-900">
                        {item.domain}
                      </h4>
                      <p className="text-slate-600">
                        {item.description}
                      </p>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}

            {/* Skills */}
            <Card className="border-slate-200">
              <CardContent className="p-6">
                <h4 className="text-lg font-semibold text-slate-900 mb-4">
                  Technologies & Outils
                </h4>
                <div className="flex flex-wrap gap-2">
                  {['PowerBI', 'Python', 'R', 'SQL', 'Tableau', 'Machine Learning', 'Statistiques', 'Azure', 'Excel'].map((skill) => (
                    <span 
                      key={skill} 
                      className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-medium"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </section>
  );
};

export default About;
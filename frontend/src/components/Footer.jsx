import React from 'react';
import { Linkedin, Mail, Phone, MapPin } from 'lucide-react';

const Footer = () => {
  const currentYear = new Date().getFullYear();
  
  return (
    <footer className="bg-slate-900 text-white py-16">
      <div className="container mx-auto px-4">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* Brand */}
          <div className="space-y-4">
            <h3 className="text-xl font-bold">
              DataScience QC
            </h3>
            <p className="text-slate-300 text-sm leading-relaxed">
              Expert en science des données basé au Québec, spécialisé dans l'application 
              de méthodes statistiques aux secteurs de la finance, santé et marketing.
            </p>
            <div className="flex space-x-4">
              <div className="w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center">
                <Linkedin className="w-4 h-4" />
              </div>
              <div className="w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center">
                <Mail className="w-4 h-4" />
              </div>
            </div>
          </div>

          {/* Services */}
          <div className="space-y-4">
            <h4 className="text-lg font-semibold">Services</h4>
            <ul className="space-y-2 text-slate-300">
              <li><a href="#services" className="hover:text-white transition-colors">Tableaux de Bord PowerBI</a></li>
              <li><a href="#services" className="hover:text-white transition-colors">Prédictions Financières</a></li>
              <li><a href="#services" className="hover:text-white transition-colors">Études Statistiques</a></li>
              <li><a href="#services" className="hover:text-white transition-colors">Consultation Data</a></li>
            </ul>
          </div>

          {/* Domaines */}
          <div className="space-y-4">
            <h4 className="text-lg font-semibold">Domaines d'Expertise</h4>
            <ul className="space-y-2 text-slate-300">
              <li>Finance & Risques</li>
              <li>Santé Publique</li>
              <li>Marketing Digital</li>
              <li>Analyse Prédictive</li>
            </ul>
          </div>

          {/* Contact */}
          <div className="space-y-4">
            <h4 className="text-lg font-semibold">Contact</h4>
            <div className="space-y-3 text-slate-300">
              <div className="flex items-center space-x-3">
                <MapPin className="w-4 h-4" />
                <span className="text-sm">Québec, Canada</span>
              </div>
              <div className="flex items-center space-x-3">
                <Phone className="w-4 h-4" />
                <span className="text-sm">+1 (418) 555-0123</span>
              </div>
              <div className="flex items-center space-x-3">
                <Mail className="w-4 h-4" />
                <span className="text-sm">contact@datascience-qc.com</span>
              </div>
            </div>
          </div>
        </div>

        {/* Bottom Section */}
        <div className="border-t border-slate-800 mt-12 pt-8">
          <div className="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
            <div className="text-slate-400 text-sm">
              © {currentYear} DataScience QC. Tous droits réservés.
            </div>
            <div className="flex space-x-6 text-slate-400 text-sm">
              <a href="#" className="hover:text-white transition-colors">Confidentialité</a>
              <a href="#" className="hover:text-white transition-colors">Conditions</a>
              <a href="#articles" className="hover:text-white transition-colors">Articles</a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
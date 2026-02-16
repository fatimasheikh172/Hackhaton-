import React, { useState, useEffect } from "react";
import Head from "next/head";
import { useRouter } from "next/router";
import { motion } from "framer-motion";
import {
  Menu,
  X,
  Sun,
  Moon,
  CheckCircle,
  Users,
  Zap,
  Shield,
  ChevronRight,
  Play,
  Github,
  Twitter,
  Linkedin
} from "lucide-react";
import ChatWindow from "../components/ChatWindow";

const ModernHomePage = () => {
  const router = useRouter();
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [darkMode, setDarkMode] = useState(true);
  const [scrollY, setScrollY] = useState(0);

  useEffect(() => {
    const handleScroll = () => setScrollY(window.scrollY);
    window.addEventListener("scroll", handleScroll);
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  const features = [
    {
      icon: <CheckCircle className="w-8 h-8 text-indigo-400" />,
      title: "Smart Task Management",
      description: "AI-powered task organization that learns your workflow"
    },
    {
      icon: <Zap className="w-8 h-8 text-yellow-400" />,
      title: "Lightning Fast",
      description: "Optimized for speed and performance"
    },
    {
      icon: <Shield className="w-8 h-8 text-emerald-400" />,
      title: "Enterprise Security",
      description: "Bank-level security for your data"
    },
    {
      icon: <Users className="w-8 h-8 text-violet-400" />,
      title: "Team Collaboration",
      description: "Seamless teamwork with real-time updates"
    }
  ];

  return (
    <div className="min-h-screen bg-[#0B0B10] text-white transition-colors duration-300">
      <Head>
        <title>TaskFlow | Professional Task Management Platform</title>
        <meta name="description" content="Professional task management platform with enterprise-grade security" />
      </Head>

      {/* Navigation */}
      <nav className={`fixed w-full z-50 transition-all duration-300 ${scrollY > 50 ? 'glass-bg py-3 shadow-sm' : 'bg-transparent py-6'}`}>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center">
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              className="flex items-center space-x-2"
            >
              <div className="w-10 h-10 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-700 flex items-center justify-center">
                <CheckCircle className="w-6 h-6 text-white" />
              </div>
              <span className="text-xl font-bold bg-gradient-to-r from-indigo-400 to-purple-500 bg-clip-text text-transparent">TaskFlow</span>
            </motion.div>

            {/* Desktop Navigation */}
            <div className="hidden md:flex items-center space-x-8">
              <a href="#features" className="hover:text-indigo-400 transition-colors font-medium">Features</a>
              <button
                onClick={() => setDarkMode(!darkMode)}
                className="p-2 rounded-full hover:bg-slate-700/50 transition-colors"
                aria-label={darkMode ? "Switch to light mode" : "Switch to dark mode"}
              >
                <Sun className="w-5 h-5 text-indigo-400" />
              </button>
              <button
                onClick={() => router.push('/login')}
                className="px-6 py-2 rounded-full bg-gradient-to-r from-indigo-600 to-purple-700 text-white font-medium hover:shadow-lg transition-all focus:ring-2 focus:ring-indigo-500 focus:outline-none"
              >
                Get Started
              </button>
            </div>

            {/* Mobile menu button */}
            <button
              className="md:hidden p-2 rounded-lg hover:bg-slate-700/50 transition-colors"
              onClick={() => setIsMenuOpen(!isMenuOpen)}
              aria-expanded={isMenuOpen}
              aria-label="Toggle navigation menu"
            >
              {isMenuOpen ? <X className="w-6 h-6 text-indigo-400" /> : <Menu className="w-6 h-6 text-indigo-400" />}
            </button>
          </div>
        </div>

        {/* Mobile Menu */}
        {isMenuOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: "auto" }}
            exit={{ opacity: 0, height: 0 }}
            className="md:hidden glass-card rounded-xl mx-4 mt-2 p-4 border border-white/10 shadow-xl"
          >
            <div className="flex flex-col space-y-4">
              <a
                href="#features"
                className="hover:text-indigo-400 transition-colors font-medium py-2"
                onClick={() => setIsMenuOpen(false)}
              >
                Features
              </a>
              <div className="flex items-center justify-between pt-4 border-t border-white/10">
                <button
                  onClick={() => {
                    setDarkMode(!darkMode);
                    setIsMenuOpen(false);
                  }}
                  className="p-2 rounded-full hover:bg-slate-700/50 transition-colors flex items-center"
                  aria-label={darkMode ? "Switch to light mode" : "Switch to dark mode"}
                >
                  <Sun className="w-5 h-5 text-indigo-400" />
                  <span className="ml-2 text-sm text-indigo-400">{darkMode ? "Light Mode" : "Dark Mode"}</span>
                </button>
                <button
                  onClick={() => router.push('/login')}
                  className="px-6 py-2 rounded-full bg-gradient-to-r from-indigo-600 to-purple-700 text-white font-medium focus:ring-2 focus:ring-indigo-500 focus:outline-none"
                >
                  Get Started
                </button>
              </div>
            </div>
          </motion.div>
        )}
      </nav>

      {/* Hero Section */}
      <section className="pt-32 pb-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="text-center">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8 }}
            >
              <h1 className="text-5xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-indigo-400 via-purple-500 to-pink-500 bg-clip-text text-transparent">
                Streamline Your Workflow
              </h1>
              <p className="text-xl md:text-2xl text-[#B3B3B3] mb-8 max-w-3xl mx-auto">
                Professional task management platform with enterprise-grade security and seamless collaboration.
              </p>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 0.2 }}
              className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-16"
            >
              <button
                onClick={() => router.push('/register')}
                className="px-8 py-4 rounded-full bg-gradient-to-r from-indigo-600 to-purple-700 text-white font-bold text-lg hover:shadow-xl transition-all flex items-center gap-2"
              >
                Start Free Trial
                <ChevronRight className="w-5 h-5" />
              </button>
              <button
                onClick={() => {}}
                className="px-8 py-4 rounded-full border border-white/20 text-[#B3B3B3] font-bold text-lg hover:bg-white/10 transition-all flex items-center gap-2"
              >
                <Play className="w-5 h-5 text-indigo-400" />
                Watch Demo
              </button>
            </motion.div>

            {/* Stats */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 0.4 }}
              className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-4xl mx-auto"
            >
              <div className="text-center p-6 glass-card rounded-xl border border-white/10">
                <div className="text-4xl font-bold text-indigo-400 mb-2">99.9%</div>
                <div className="text-[#B3B3B3]">Uptime Guarantee</div>
              </div>
              <div className="text-center p-6 glass-card rounded-xl border border-white/10">
                <div className="text-4xl font-bold text-purple-400 mb-2">50K+</div>
                <div className="text-[#B3B3B3]">Active Users</div>
              </div>
              <div className="text-center p-6 glass-card rounded-xl border border-white/10">
                <div className="text-4xl font-bold text-pink-400 mb-2">4.9/5</div>
                <div className="text-[#B3B3B3]">User Rating</div>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4 text-white">Professional Features</h2>
            <p className="text-xl text-[#B3B3B3] max-w-2xl mx-auto">
              Everything you need to manage tasks, collaborate with teams, and boost productivity
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                viewport={{ once: true }}
                className="glass-card p-6 rounded-2xl border border-white/10 shadow-sm hover:shadow-xl transition-all transform hover:-translate-y-1"
              >
                <div className="mb-4">{feature.icon}</div>
                <h3 className="text-xl font-bold mb-2 text-white">{feature.title}</h3>
                <p className="text-[#B3B3B3]">{feature.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                className="glass-card p-8 rounded-3xl border border-white/10 shadow-xl backdrop-blur-sm"
              >
                <h2 className="text-3xl md:text-4xl font-bold mb-4 text-white">Ready to Transform Your Workflow?</h2>
                <p className="text-xl text-[#B3B3B3] mb-8">
                  Join thousands of teams already using TaskFlow to boost productivity
                </p>
                <button
                  onClick={() => router.push('/register')}
                  className="px-8 py-4 rounded-full bg-gradient-to-r from-indigo-600 to-purple-700 text-white font-bold text-lg hover:shadow-xl transition-all transform hover:scale-105"
                >
                  Get Started 
                </button>
              </motion.div>
            </div>
            <div>
              <div className="glass-card p-6 rounded-2xl border border-white/10 shadow-lg">
                <h3 className="text-xl font-bold mb-4 text-white flex items-center">
                  <span className="w-3 h-3 bg-green-500 rounded-full mr-2"></span>
                  Try Our AI Assistant
                </h3>
                <ChatWindow />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 px-4 sm:px-6 lg:px-8 border-t border-white/10 glass-bg">
        <div className="max-w-7xl mx-auto">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="flex items-center space-x-2 mb-4 md:mb-0">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-r from-indigo-600 to-purple-700 flex items-center justify-center">
                <CheckCircle className="w-5 h-5 text-white" />
              </div>
              <span className="text-lg font-bold bg-gradient-to-r from-indigo-400 to-purple-500 bg-clip-text text-transparent">TaskFlow</span>
            </div>

            <div className="flex space-x-6">
              <a href="#" className="text-[#7C7C7C] hover:text-indigo-400 transition-colors">
                <Github className="w-6 h-6" />
              </a>
              <a href="#" className="text-[#7C7C7C] hover:text-indigo-400 transition-colors">
                <Twitter className="w-6 h-6" />
              </a>
              <a href="#" className="text-[#7C7C7C] hover:text-indigo-400 transition-colors">
                <Linkedin className="w-6 h-6" />
              </a>
            </div>
          </div>

          <div className="mt-8 pt-8 border-t border-white/10 text-center text-[#7C7C7C]">
            <p>&copy; 2026 TaskFlow. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default ModernHomePage;
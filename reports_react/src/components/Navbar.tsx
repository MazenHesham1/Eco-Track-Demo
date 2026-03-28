import { useState } from 'react';
import { motion } from 'framer-motion';
import { Leaf, Search, Menu, X, User } from 'lucide-react';

const navLinks = [
  { name: 'Home', href: '#' },
  { name: 'About', href: '#' },
  { name: 'Services', href: '#' },
  { name: 'Reports', href: '#', active: true },
  { name: 'Map', href: '#' },
  { name: 'Contact', href: '#' },
];

export default function Navbar() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <motion.nav
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: [0.4, 0, 0.2, 1] }}
      className="fixed top-0 left-0 right-0 z-50 bg-white border-b border-gray-200"
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-eco-primary-50 flex items-center justify-center">
              <Leaf className="w-5 h-5 text-eco-primary" />
            </div>
            <span className="text-lg font-semibold text-gray-900">Eco Track</span>
          </div>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center gap-8">
            {navLinks.map((link) => (
              <a
                key={link.name}
                href={link.href}
                className={`text-sm font-medium transition-colors duration-150 ${
                  link.active
                    ? 'text-eco-primary'
                    : 'text-gray-500 hover:text-eco-primary'
                }`}
              >
                {link.name}
              </a>
            ))}
          </div>

          {/* Right Side Icons */}
          <div className="flex items-center gap-4">
            <button className="p-2 text-gray-500 hover:text-eco-primary transition-colors duration-150">
              <Search className="w-5 h-5" />
            </button>
            <button className="hidden sm:flex items-center justify-center w-8 h-8 rounded-full bg-gray-100 text-gray-500 hover:bg-eco-primary-50 hover:text-eco-primary transition-colors duration-150">
              <User className="w-4 h-4" />
            </button>

            {/* Mobile Menu Button */}
            <button
              className="md:hidden p-2 text-gray-500 hover:text-gray-900 transition-colors duration-150"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            >
              {mobileMenuOpen ? (
                <X className="w-5 h-5" />
              ) : (
                <Menu className="w-5 h-5" />
              )}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Menu */}
      {mobileMenuOpen && (
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          exit={{ opacity: 0, x: 20 }}
          transition={{ duration: 0.3 }}
          className="md:hidden bg-white border-t border-gray-200"
        >
          <div className="px-4 py-3 space-y-2">
            {navLinks.map((link) => (
              <a
                key={link.name}
                href={link.href}
                className={`block px-3 py-2 rounded-md text-sm font-medium transition-colors duration-150 ${
                  link.active
                    ? 'bg-eco-primary-50 text-eco-primary'
                    : 'text-gray-500 hover:bg-gray-50 hover:text-eco-primary'
                }`}
              >
                {link.name}
              </a>
            ))}
          </div>
        </motion.div>
      )}
    </motion.nav>
  );
}

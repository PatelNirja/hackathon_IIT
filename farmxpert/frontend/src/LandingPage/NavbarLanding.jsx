import { useState } from "react"
import { useNavigate, useLocation } from "react-router-dom"
import { Menu, X, Leaf } from "lucide-react"
import '../styles/LandingPage/NavbarLanding.css';
import '../styles/LandingPage/LandingPage.css';

export default function Navbar() {
  const [isMenuOpen, setIsMenuOpen] = useState(false)
  const navigate = useNavigate()
  const location = useLocation()

  const navLinks = [
    { name: "Home", path: "/" },
    { name: "About", path: "/about" },
    { name: "Contact", path: "/contact" },
  ]

  const isActive = (path) => location.pathname === path

  const handleNavClick = (path) => {
    navigate(path)
    setIsMenuOpen(false)
  }

  return (
    <header className="header">
      <div className="container1">
        <nav className="navbar">
          <button className="logo" onClick={() => handleNavClick("/")}>
            <Leaf className="logo-icon" />
            <span>FarmXpert</span>
          </button>

          {/* Desktop Navigation */}
          {/* <ul className="nav-links">
            {navLinks.map((link) => (
              <li key={link.path}>
                <a 
                  href="#" 
                  className={`nav-link ${isActive(link.path) ? "active" : ""}`}
                  onClick={() => handleNavClick(link.path)}
                >
                  {link.name}
                </a>
              </li>
            ))}
          </ul> */}

          <div className="nav-actions">
            <button 
              className="action-link action-link--secondary"
              onClick={() => handleNavClick("/login")}
            >
              Log In
            </button>
            <button 
              className="action-link action-link--primary"
              onClick={() => handleNavClick("/register")}
            >
              Sign Up
            </button>
          </div>

          {/* Mobile Navigation */}
          <div className="mobile-nav-toggle">
            <button
              className="mobile-menu-toggle"
              aria-label="Toggle menu"
              onClick={() => setIsMenuOpen(!isMenuOpen)}
            >
              {isMenuOpen ? <X size={24} /> : <Menu size={24} />}
            </button>
          </div>
        </nav>

        {/* Mobile Menu Popup */}
        {isMenuOpen && (
          <>
            {/* Backdrop */}
            <div 
              className="mobile-menu-backdrop"
              onClick={() => setIsMenuOpen(false)}
            />
            
            {/* Popup Menu */}
            <div className="mobile-menu-popup">
              {/* Header */}
              <div className="mobile-menu-header">
                <div className="mobile-menu-title">Menu</div>
                <button
                  className="mobile-menu-close"
                  onClick={() => setIsMenuOpen(false)}
                >
                  <X size={20} />
                </button>
              </div>
              
              {/* Navigation Links */}
              <ul className="mobile-nav-list">
                {navLinks.map((link) => (
                  <li key={link.path} className="mobile-nav-item">
                    <button
                      className={`mobile-nav-link ${isActive(link.path) ? "active" : ""}`}
                      onClick={() => handleNavClick(link.path)}
                    >
                      {link.name}
                    </button>
                  </li>
                ))}
              </ul>
              
              {/* Action Buttons */}
              <div className="mobile-nav-actions">
                <button
                  className="mobile-btn mobile-btn-secondary"
                  onClick={() => handleNavClick("/login")}
                >
                  Log In
                </button>
                <button
                  className="mobile-btn mobile-btn-primary"
                  onClick={() => handleNavClick("/register")}
                >
                  Sign Up
                </button>
              </div>
            </div>
          </>
        )}
      </div>
    </header>
  )
}
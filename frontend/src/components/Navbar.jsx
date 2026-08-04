import React, { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'
import { FaDroplet, FaBars, FaXmark, FaRightFromBracket } from 'react-icons/fa6'

const Navbar = () => {
  const { isAuthenticated, user, logout } = useAuth()
  const navigate = useNavigate()
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">
          <FaDroplet className="navbar-icon" />
          Blood Donation
        </Link>

        <button
          className="navbar-toggle"
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
        >
          {mobileMenuOpen ? <FaTimes /> : <FaBars />}
        </button>

        <div className={`navbar-menu ${mobileMenuOpen ? 'active' : ''}`}>
          <Link to="/" className="navbar-link">
            Home
          </Link>
          <Link to="/about" className="navbar-link">
            About
          </Link>

          {!isAuthenticated ? (
            <>
              <Link to="/login" className="navbar-link">
                Login
              </Link>
              <Link to="/register" className="navbar-link navbar-link-primary">
                Register
              </Link>
            </>
          ) : (
            <>
              {user?.role === 'donor' && (
                <Link to="/donor/dashboard" className="navbar-link">
                  Dashboard
                </Link>
              )}
              {user?.role === 'recipient' && (
                <Link to="/recipient/dashboard" className="navbar-link">
                  Dashboard
                </Link>
              )}
              {user?.role === 'hospital' && (
                <Link to="/hospital/dashboard" className="navbar-link">
                  Dashboard
                </Link>
              )}
              {user?.role === 'admin' && (
                <Link to="/admin/dashboard" className="navbar-link">
                  Dashboard
                </Link>
              )}
              <Link to="/profile" className="navbar-link">
                {user?.name}
              </Link>
              <button onClick={handleLogout} className="navbar-link navbar-link-danger">
                <FaRightFromBracket /> Logout
              </button>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}

export default Navbar

import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import PrivateRoute from './components/PrivateRoute'

// Pages
import Home from './pages/Home'
import About from './pages/About'
import Login from './pages/Login'
import Register from './pages/Register'
import Profile from './pages/Profile'
import DonorDashboard from './pages/donor/Dashboard'
import RegisterDonor from './pages/donor/RegisterDonor'
import RecipientDashboard from './pages/recipient/Dashboard'
import HospitalDashboard from './pages/hospital/Dashboard'
import AdminDashboard from './pages/admin/Dashboard'

function App() {
  return (
    <Router>
      <AuthProvider>
        <Routes>
          {/* Public Routes */}
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Protected Routes */}
          <Route
            path="/profile"
            element={
              <PrivateRoute>
                <Profile />
              </PrivateRoute>
            }
          />

          {/* Donor Routes */}
          <Route
            path="/donor/dashboard"
            element={
              <PrivateRoute allowedRoles={['donor']}>
                <DonorDashboard />
              </PrivateRoute>
            }
          />
          <Route
            path="/donor/register"
            element={
              <PrivateRoute>
                <RegisterDonor />
              </PrivateRoute>
            }
          />

          {/* Recipient Routes */}
          <Route
            path="/recipient/dashboard"
            element={
              <PrivateRoute allowedRoles={['recipient']}>
                <RecipientDashboard />
              </PrivateRoute>
            }
          />

          {/* Hospital Routes */}
          <Route
            path="/hospital/dashboard"
            element={
              <PrivateRoute allowedRoles={['hospital']}>
                <HospitalDashboard />
              </PrivateRoute>
            }
          />

          {/* Admin Routes */}
          <Route
            path="/admin/dashboard"
            element={
              <PrivateRoute allowedRoles={['admin']}>
                <AdminDashboard />
              </PrivateRoute>
            }
          />

          {/* Catch all */}
          <Route path="*" element={<Navigate to="/" />} />
        </Routes>
      </AuthProvider>
    </Router>
  )
}

export default App

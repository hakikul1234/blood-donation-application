import React, { useState, useEffect } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { adminService } from '../../services/adminService'
import { FaUsers, FaHospital, FaTint, FaFileAlt } from 'react-icons/fa'
import MainLayout from '../../layouts/MainLayout'

const AdminDashboard = () => {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await adminService.getDashboard()
        if (response.success) {
          setStats(response.data)
        }
      } catch (err) {
        setError(err.message || 'Failed to fetch dashboard stats')
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
  }, [])

  if (loading) {
    return <MainLayout><div className="loader">Loading...</div></MainLayout>
  }

  return (
    <MainLayout>
      <div className="dashboard-container">
        <h1>Admin Dashboard</h1>

        {error && <div className="alert alert-danger">{error}</div>}

        {/* Statistics Cards */}
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-icon"><FaUsers /></div>
            <h3>{stats?.total_users || 0}</h3>
            <p>Total Users</p>
          </div>
          <div className="stat-card">
            <div className="stat-icon"><FaTint /></div>
            <h3>{stats?.total_donors || 0}</h3>
            <p>Total Donors</p>
          </div>
          <div className="stat-card">
            <div className="stat-icon"><FaHospital /></div>
            <h3>{stats?.total_hospitals || 0}</h3>
            <p>Total Hospitals</p>
          </div>
          <div className="stat-card">
            <div className="stat-icon"><FaFileAlt /></div>
            <h3>{stats?.total_requests || 0}</h3>
            <p>Blood Requests</p>
          </div>
          <div className="stat-card">
            <div className="stat-icon"><FaTint /></div>
            <h3>{stats?.pending_requests || 0}</h3>
            <p>Pending Requests</p>
          </div>
          <div className="stat-card">
            <div className="stat-icon"><FaUsers /></div>
            <h3>{stats?.total_donations || 0}</h3>
            <p>Total Donations</p>
          </div>
        </div>

        {/* Management Sections */}
        <div className="management-grid">
          <div className="management-card">
            <h2>Users</h2>
            <p>Manage all registered users</p>
            <Link to="/admin/users" className="btn btn-primary btn-sm">Manage Users</Link>
          </div>
          <div className="management-card">
            <h2>Donors</h2>
            <p>View and manage donor profiles</p>
            <Link to="/admin/donors" className="btn btn-primary btn-sm">Manage Donors</Link>
          </div>
          <div className="management-card">
            <h2>Hospitals</h2>
            <p>Manage hospital registrations</p>
            <Link to="/admin/hospitals" className="btn btn-primary btn-sm">Manage Hospitals</Link>
          </div>
          <div className="management-card">
            <h2>Blood Requests</h2>
            <p>Review and manage requests</p>
            <Link to="/admin/requests" className="btn btn-primary btn-sm">Manage Requests</Link>
          </div>
          <div className="management-card">
            <h2>Inventory</h2>
            <p>Monitor blood inventory</p>
            <Link to="/admin/inventory" className="btn btn-primary btn-sm">View Inventory</Link>
          </div>
          <div className="management-card">
            <h2>Reports</h2>
            <p>Generate system reports</p>
            <Link to="/admin/reports" className="btn btn-primary btn-sm">View Reports</Link>
          </div>
        </div>
      </div>
    </MainLayout>
  )
}

export default AdminDashboard

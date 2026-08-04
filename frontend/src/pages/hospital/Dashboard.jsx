import React, { useState, useEffect } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { hospitalService } from '../../services/hospitalService'
import { FaFlask, FaFileAlt, FaEdit, FaPlus } from 'react-icons/fa'
import MainLayout from '../../layouts/MainLayout'

const HospitalDashboard = () => {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [profile, setProfile] = useState(null)
  const [inventory, setInventory] = useState([])
  const [requests, setRequests] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchHospitalData = async () => {
      try {
        const profileResponse = await hospitalService.getProfile()
        if (profileResponse.success) {
          setProfile(profileResponse.data)
        }

        const inventoryResponse = await hospitalService.getInventory()
        if (inventoryResponse.success) {
          setInventory(inventoryResponse.data)
        }

        const requestsResponse = await hospitalService.getRequests()
        if (requestsResponse.success) {
          setRequests(requestsResponse.data)
        }
      } catch (err) {
        setError(err.message || 'Failed to fetch hospital data')
      } finally {
        setLoading(false)
      }
    }

    fetchHospitalData()
  }, [])

  if (loading) {
    return <MainLayout><div className="loader">Loading...</div></MainLayout>
  }

  return (
    <MainLayout>
      <div className="dashboard-container">
        <h1>Hospital Dashboard</h1>

        {error && <div className="alert alert-danger">{error}</div>}

        <div className="dashboard-grid">
          {/* Profile Card */}
          {profile && (
            <div className="dashboard-card">
              <h2>Hospital Information</h2>
              <div className="profile-info">
                <p><strong>Name:</strong> {profile.name}</p>
                <p><strong>License:</strong> {profile.license_number}</p>
                <p><strong>Location:</strong> {profile.city}, {profile.state}</p>
                <p><strong>Email:</strong> {profile.email}</p>
                <p><strong>Phone:</strong> {profile.phone}</p>
              </div>
              <Link to="/hospital/profile" className="btn btn-primary btn-sm">
                <FaEdit /> Edit Profile
              </Link>
            </div>
          )}

          {/* Quick Actions */}
          <div className="dashboard-card">
            <h2>Quick Actions</h2>
            <div className="quick-actions">
              <Link to="/hospital/inventory" className="action-btn">
                <FaFlask /> Manage Inventory
              </Link>
              <Link to="/hospital/donation" className="action-btn">
                <FaPlus /> Record Donation
              </Link>
            </div>
          </div>

          {/* Blood Inventory */}
          <div className="dashboard-card full-width">
            <h2>Blood Inventory</h2>
            {inventory.length > 0 ? (
              <div className="inventory-grid">
                {inventory.map(item => (
                  <div key={item.id} className="inventory-card">
                    <h3>{item.blood_group}</h3>
                    <p className="inventory-units">{item.units} Units</p>
                    <p className="inventory-date">Updated: {new Date(item.updated_at).toLocaleDateString()}</p>
                  </div>
                ))}
              </div>
            ) : (
              <p className="no-data">No inventory records</p>
            )}
          </div>

          {/* Pending Requests */}
          <div className="dashboard-card full-width">
            <h2>Blood Requests</h2>
            {requests.length > 0 ? (
              <div className="table-responsive">
                <table className="table">
                  <thead>
                    <tr>
                      <th>Date</th>
                      <th>Recipient</th>
                      <th>Blood Group</th>
                      <th>Units</th>
                      <th>Status</th>
                      <th>Urgency</th>
                      <th>Actions</th>
                    </tr>
                  </thead>
                  <tbody>
                    {requests.map(request => (
                      <tr key={request.id}>
                        <td>{new Date(request.created_at).toLocaleDateString()}</td>
                        <td>{request.recipient_name}</td>
                        <td><span className="badge badge-danger">{request.blood_group}</span></td>
                        <td>{request.units}</td>
                        <td>
                          <span className={`badge badge-${getStatusColor(request.status)}`}>
                            {request.status}
                          </span>
                        </td>
                        <td>
                          <span className={`badge badge-${getUrgencyColor(request.urgency)}`}>
                            {request.urgency}
                          </span>
                        </td>
                        <td>
                          {request.status === 'pending' && (
                            <>
                              <button className="btn btn-sm btn-success">Approve</button>
                              <button className="btn btn-sm btn-danger">Reject</button>
                            </>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="no-data">No blood requests</p>
            )}
          </div>
        </div>
      </div>
    </MainLayout>
  )
}

const getStatusColor = (status) => {
  switch(status) {
    case 'approved': return 'success'
    case 'rejected': return 'danger'
    case 'pending': return 'warning'
    case 'completed': return 'info'
    default: return 'secondary'
  }
}

const getUrgencyColor = (urgency) => {
  switch(urgency) {
    case 'critical': return 'danger'
    case 'urgent': return 'warning'
    case 'normal': return 'info'
    default: return 'secondary'
  }
}

export default HospitalDashboard

import React, { useState, useEffect } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { recipientService } from '../../services/recipientService'
import { FaPlus, FaList, FaEdit } from 'react-icons/fa'
import MainLayout from '../../layouts/MainLayout'

const RecipientDashboard = () => {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [profile, setProfile] = useState(null)
  const [requests, setRequests] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchRecipientData = async () => {
      try {
        const profileResponse = await recipientService.getProfile()
        if (profileResponse.success) {
          setProfile(profileResponse.data)
        }

        const requestsResponse = await recipientService.getRequests()
        if (requestsResponse.success) {
          setRequests(requestsResponse.data)
        }
      } catch (err) {
        setError(err.message || 'Failed to fetch recipient data')
      } finally {
        setLoading(false)
      }
    }

    fetchRecipientData()
  }, [])

  if (loading) {
    return <MainLayout><div className="loader">Loading...</div></MainLayout>
  }

  return (
    <MainLayout>
      <div className="dashboard-container">
        <h1>Recipient Dashboard</h1>

        {error && <div className="alert alert-danger">{error}</div>}

        <div className="dashboard-grid">
          {/* Profile Card */}
          {profile && (
            <div className="dashboard-card">
              <h2>Your Profile</h2>
              <div className="profile-info">
                <p><strong>Name:</strong> {profile.name}</p>
                <p><strong>Blood Group Needed:</strong> <span className="badge badge-danger">{profile.blood_group}</span></p>
                <p><strong>Location:</strong> {profile.city}, {profile.state}</p>
              </div>
              <Link to="/recipient/profile" className="btn btn-primary btn-sm">
                <FaEdit /> Edit Profile
              </Link>
            </div>
          )}

          {/* Quick Actions */}
          <div className="dashboard-card">
            <h2>Quick Actions</h2>
            <div className="quick-actions">
              <Link to="/recipient/request-blood" className="action-btn">
                <FaPlus /> Request Blood
              </Link>
              <Link to="/recipient/search" className="action-btn">
                <FaList /> Search Blood
              </Link>
            </div>
          </div>

          {/* Blood Requests */}
          <div className="dashboard-card full-width">
            <h2>Your Blood Requests</h2>
            {requests.length > 0 ? (
              <div className="table-responsive">
                <table className="table">
                  <thead>
                    <tr>
                      <th>Date</th>
                      <th>Blood Group</th>
                      <th>Units</th>
                      <th>Hospital</th>
                      <th>Status</th>
                      <th>Urgency</th>
                    </tr>
                  </thead>
                  <tbody>
                    {requests.map(request => (
                      <tr key={request.id}>
                        <td>{new Date(request.created_at).toLocaleDateString()}</td>
                        <td><span className="badge badge-danger">{request.blood_group}</span></td>
                        <td>{request.units}</td>
                        <td>{request.hospital_name}</td>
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
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="no-data">No blood requests yet</p>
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

export default RecipientDashboard

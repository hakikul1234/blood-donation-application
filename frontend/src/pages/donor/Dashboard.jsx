import React, { useState, useEffect } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { donorService } from '../../services/donorService'
import { FaHeartbeat, FaHistory, FaEdit } from 'react-icons/fa'
import MainLayout from '../../layouts/MainLayout'

const DonorDashboard = () => {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [profile, setProfile] = useState(null)
  const [donations, setDonations] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchDonorData = async () => {
      try {
        const profileResponse = await donorService.getProfile()
        if (profileResponse.success) {
          setProfile(profileResponse.data)
        }

        const donationResponse = await donorService.getDonationHistory()
        if (donationResponse.success) {
          setDonations(donationResponse.data)
        }
      } catch (err) {
        setError(err.message || 'Failed to fetch donor data')
      } finally {
        setLoading(false)
      }
    }

    fetchDonorData()
  }, [])

  if (loading) {
    return <MainLayout><div className="loader">Loading...</div></MainLayout>
  }

  return (
    <MainLayout>
      <div className="dashboard-container">
        <h1>Donor Dashboard</h1>

        {error && <div className="alert alert-danger">{error}</div>}

        <div className="dashboard-grid">
          {/* Profile Card */}
          {profile && (
            <div className="dashboard-card">
              <h2>Your Profile</h2>
              <div className="profile-info">
                <p><strong>Name:</strong> {profile.name}</p>
                <p><strong>Blood Group:</strong> <span className="badge badge-danger">{profile.blood_group}</span></p>
                <p><strong>Age:</strong> {profile.age}</p>
                <p><strong>Weight:</strong> {profile.weight} kg</p>
                <p><strong>Location:</strong> {profile.city}, {profile.state}</p>
                <p>
                  <strong>Status:</strong>
                  <span className={`badge ${profile.availability ? 'badge-success' : 'badge-warning'}`}>
                    {profile.availability ? 'Available' : 'Not Available'}
                  </span>
                </p>
                {profile.last_donation && (
                  <p><strong>Last Donation:</strong> {new Date(profile.last_donation).toLocaleDateString()}</p>
                )}
              </div>
              <Link to="/donor/profile" className="btn btn-primary btn-sm">
                <FaEdit /> Edit Profile
              </Link>
            </div>
          )}

          {/* Quick Actions */}
          <div className="dashboard-card">
            <h2>Quick Actions</h2>
            <div className="quick-actions">
              <Link to="/donor/availability" className="action-btn">
                <FaHeartbeat /> Update Availability
              </Link>
              <Link to="/donor/requests" className="action-btn">
                <FaHistory /> View Requests
              </Link>
            </div>
          </div>

          {/* Donation History */}
          <div className="dashboard-card full-width">
            <h2>Donation History</h2>
            {donations.length > 0 ? (
              <div className="table-responsive">
                <table className="table">
                  <thead>
                    <tr>
                      <th>Date</th>
                      <th>Hospital</th>
                      <th>Blood Group</th>
                      <th>Units</th>
                      <th>Recipient</th>
                    </tr>
                  </thead>
                  <tbody>
                    {donations.map(donation => (
                      <tr key={donation.id}>
                        <td>{new Date(donation.date).toLocaleDateString()}</td>
                        <td>{donation.hospital_name}</td>
                        <td><span className="badge badge-danger">{donation.blood_group}</span></td>
                        <td>{donation.units}</td>
                        <td>{donation.recipient_name}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="no-data">No donation history yet</p>
            )}
          </div>
        </div>
      </div>
    </MainLayout>
  )
}

export default DonorDashboard

import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { donorService } from '../../services/donorService'
import { validateAge, validateWeight, validateBloodGroup } from '../../utils/validation'
import MainLayout from '../../layouts/MainLayout'

const RegisterDonor = () => {
  const { user, updateUser } = useAuth()
  const navigate = useNavigate()
  const [formData, setFormData] = useState({
    blood_group: '',
    age: '',
    gender: 'Male',
    weight: '',
    city: '',
    state: ''
  })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const bloodGroups = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']
  const genders = ['Male', 'Female', 'Other']

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')

    // Validation
    if (!formData.blood_group || !formData.age || !formData.weight || !formData.city || !formData.state) {
      setError('All fields are required')
      return
    }

    if (!validateBloodGroup(formData.blood_group)) {
      setError('Invalid blood group')
      return
    }

    const ageValidation = validateAge(formData.age)
    if (!ageValidation.valid) {
      setError(ageValidation.message)
      return
    }

    const weightValidation = validateWeight(formData.weight)
    if (!weightValidation.valid) {
      setError(weightValidation.message)
      return
    }

    setLoading(true)
    try {
      const response = await donorService.registerAsDonor(
        formData.blood_group,
        parseInt(formData.age),
        formData.gender,
        parseFloat(formData.weight),
        formData.city,
        formData.state
      )

      if (response.success) {
        const updatedUser = { ...user, role: 'donor' }
        updateUser(updatedUser)
        navigate('/donor/dashboard')
      } else {
        setError(response.message || 'Registration failed')
      }
    } catch (err) {
      setError(err.message || 'Registration failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <MainLayout>
      <div className="auth-container">
        <div className="auth-form">
          <h1>Register as Donor</h1>
          <form onSubmit={handleSubmit}>
            {error && <div className="alert alert-danger">{error}</div>}

            <div className="form-group">
              <label>Blood Group *</label>
              <select
                name="blood_group"
                value={formData.blood_group}
                onChange={handleChange}
                required
              >
                <option value="">Select Blood Group</option>
                {bloodGroups.map(bg => (
                  <option key={bg} value={bg}>{bg}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Age *</label>
              <input
                type="number"
                name="age"
                value={formData.age}
                onChange={handleChange}
                placeholder="Enter your age (18-65)"
                required
              />
            </div>

            <div className="form-group">
              <label>Gender *</label>
              <select
                name="gender"
                value={formData.gender}
                onChange={handleChange}
                required
              >
                {genders.map(g => (
                  <option key={g} value={g}>{g}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Weight (kg) *</label>
              <input
                type="number"
                name="weight"
                value={formData.weight}
                onChange={handleChange}
                placeholder="Enter your weight (minimum 50 kg)"
                step="0.1"
                required
              />
            </div>

            <div className="form-group">
              <label>City *</label>
              <input
                type="text"
                name="city"
                value={formData.city}
                onChange={handleChange}
                placeholder="Enter your city"
                required
              />
            </div>

            <div className="form-group">
              <label>State *</label>
              <input
                type="text"
                name="state"
                value={formData.state}
                onChange={handleChange}
                placeholder="Enter your state"
                required
              />
            </div>

            <button type="submit" className="btn btn-primary btn-block" disabled={loading}>
              {loading ? 'Registering...' : 'Register as Donor'}
            </button>
          </form>
        </div>
      </div>
    </MainLayout>
  )
}

export default RegisterDonor

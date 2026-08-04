import React from 'react'
import { Link } from 'react-router-dom'
import { FaHeartbeat, FaHandsHelping, FaHospital, FaUserMd } from 'react-icons/fa'
import MainLayout from '../layouts/MainLayout'

const Home = () => {
  return (
    <MainLayout>
      <div className="home">
        {/* Hero Section */}
        <section className="hero">
          <div className="hero-content">
            <h1>Save Lives, Donate Blood</h1>
            <p>Join our community and help save countless lives through blood donation</p>
            <div className="hero-buttons">
              <Link to="/register" className="btn btn-primary">
                Register Now
              </Link>
              <Link to="/about" className="btn btn-secondary">
                Learn More
              </Link>
            </div>
          </div>
        </section>

        {/* Statistics Section */}
        <section className="statistics">
          <div className="statistics-container">
            <div className="stat-card">
              <FaHeartbeat className="stat-icon" />
              <h3>10,000+</h3>
              <p>Active Donors</p>
            </div>
            <div className="stat-card">
              <FaHospital className="stat-icon" />
              <h3>500+</h3>
              <p>Hospitals</p>
            </div>
            <div className="stat-card">
              <FaHandsHelping className="stat-icon" />
              <h3>50,000+</h3>
              <p>Lives Saved</p>
            </div>
            <div className="stat-card">
              <FaUserMd className="stat-icon" />
              <h3>100%</h3>
              <p>Safe Transfer</p>
            </div>
          </div>
        </section>

        {/* How It Works Section */}
        <section className="how-it-works">
          <h2>How Blood Donation Works</h2>
          <div className="steps-container">
            <div className="step">
              <div className="step-number">1</div>
              <h3>Register</h3>
              <p>Create an account and become a donor</p>
            </div>
            <div className="step">
              <div className="step-number">2</div>
              <h3>Update Profile</h3>
              <p>Add your blood group and health information</p>
            </div>
            <div className="step">
              <div className="step-number">3</div>
              <h3>Donate</h3>
              <p>Visit a nearby hospital to donate blood</p>
            </div>
            <div className="step">
              <div className="step-number">4</div>
              <h3>Save Lives</h3>
              <p>Your donation helps save lives</p>
            </div>
          </div>
        </section>

        {/* Benefits Section */}
        <section className="benefits">
          <h2>Benefits of Blood Donation</h2>
          <div className="benefits-grid">
            <div className="benefit-card">
              <h3>Help Others</h3>
              <p>Your donation can save up to 3 lives per donation</p>
            </div>
            <div className="benefit-card">
              <h3>Health Check</h3>
              <p>Get free health screening with each donation</p>
            </div>
            <div className="benefit-card">
              <h3>Join Community</h3>
              <p>Be part of a caring and supportive community</p>
            </div>
            <div className="benefit-card">
              <h3>Tax Benefits</h3>
              <p>Get certificate for donation records</p>
            </div>
          </div>
        </section>

        {/* CTA Section */}
        <section className="cta-section">
          <h2>Ready to Make a Difference?</h2>
          <p>Join thousands of donors who are saving lives every day</p>
          <Link to="/register" className="btn btn-primary btn-large">
            Start Your Journey
          </Link>
        </section>
      </div>
    </MainLayout>
  )
}

export default Home

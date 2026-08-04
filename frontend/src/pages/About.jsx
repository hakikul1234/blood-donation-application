import React from 'react'
import { FaHeartbeat, FaGlobeAmericas, FaTasks, FaUsers } from 'react-icons/fa'
import MainLayout from '../layouts/MainLayout'

const About = () => {
  return (
    <MainLayout>
      <div className="about-container">
        <section className="about-hero">
          <h1>About Blood Donation Management System</h1>
          <p>Saving lives through organized blood donation</p>
        </section>

        <section className="about-content">
          <div className="about-section">
            <h2>Our Mission</h2>
            <p>
              Our mission is to create a seamless platform that connects blood donors, recipients,
              and hospitals to ensure timely availability of safe blood and blood products. We believe
              that organized blood donation can save countless lives and reduce mortality rates due to
              blood shortage.
            </p>
          </div>

          <div className="about-section">
            <h2>Our Vision</h2>
            <p>
              We envision a world where no one dies due to lack of blood. Through technology and
              community effort, we aim to make blood donation accessible, safe, and rewarding for
              everyone involved.
            </p>
          </div>

          <div className="about-values">
            <h2>Our Values</h2>
            <div className="values-grid">
              <div className="value-card">
                <FaHeartbeat className="value-icon" />
                <h3>Compassion</h3>
                <p>We care deeply about saving lives and supporting those in need</p>
              </div>
              <div className="value-card">
                <FaGlobeAmericas className="value-icon" />
                <h3>Accessibility</h3>
                <p>Making blood donation accessible to everyone, everywhere</p>
              </div>
              <div className="value-card">
                <FaTasks className="value-icon" />
                <h3>Efficiency</h3>
                <p>Streamlining processes to ensure timely help for those in crisis</p>
              </div>
              <div className="value-card">
                <FaUsers className="value-icon" />
                <h3>Community</h3>
                <p>Building a strong community of donors committed to helping others</p>
              </div>
            </div>
          </div>

          <div className="about-section">
            <h2>Why Blood Donation Matters</h2>
            <p>
              Every single day, thousands of patients require blood transfusions for various reasons:
              accidents, surgeries, cancer treatments, and blood disorders. One blood donation can
              help up to three different patients and potentially save three lives. By donating blood,
              you become a hero for someone in critical need.
            </p>
          </div>

          <div className="about-section">
            <h2>How We Help</h2>
            <ul className="help-list">
              <li>Connect willing donors with people in need</li>
              <li>Provide hospitals with real-time blood availability information</li>
              <li>Track donation history and ensure safe practices</li>
              <li>Manage blood inventory efficiently</li>
              <li>Facilitate urgent blood requests for emergency situations</li>
              <li>Build a community of responsible blood donors</li>
            </ul>
          </div>

          <div className="about-stats">
            <h2>Impact By Numbers</h2>
            <div className="stats-container">
              <div className="stat">
                <h3>10,000+</h3>
                <p>Active Donors</p>
              </div>
              <div className="stat">
                <h3>500+</h3>
                <p>Partner Hospitals</p>
              </div>
              <div className="stat">
                <h3>50,000+</h3>
                <p>Lives Saved</p>
              </div>
              <div className="stat">
                <h3>100%</h3>
                <p>Safe Transfer</p>
              </div>
            </div>
          </div>

          <div className="about-section">
            <h2>Eligibility to Donate Blood</h2>
            <div className="eligibility">
              <div className="eligibility-card">
                <h3>Must Be:</h3>
                <ul>
                  <li>Between 18 and 65 years old</li>
                  <li>Weigh at least 50 kg (110 lbs)</li>
                  <li>In good health on the day of donation</li>
                  <li>Not pregnant or breastfeeding</li>
                  <li>Free from infections and serious illnesses</li>
                </ul>
              </div>
            </div>
          </div>

          <div className="about-section">
            <h2>Benefits of Blood Donation</h2>
            <div className="benefits-list">
              <div className="benefit">
                <h3>Health Screening</h3>
                <p>Receive free health screening including blood pressure, cholesterol, and blood type testing</p>
              </div>
              <div className="benefit">
                <h3>Life Saving</h3>
                <p>Your donation can save up to 3 lives with a single donation</p>
              </div>
              <div className="benefit">
                <h3>Health Benefits</h3>
                <p>Regular donation can help reduce iron levels and improve cardiovascular health</p>
              </div>
              <div className="benefit">
                <h3>Community Recognition</h3>
                <p>Be recognized as a lifesaver in your community</p>
              </div>
            </div>
          </div>
        </section>
      </div>
    </MainLayout>
  )
}

export default About

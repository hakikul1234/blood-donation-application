import React from 'react'
import { FaTint } from 'react-icons/fa'

const DonationCard = ({ donation }) => {
  const donationDate = new Date(donation.date)
  const formattedDate = donationDate.toLocaleDateString()

  return (
    <div className="donation-card">
      <div className="donation-header">
        <FaTint className="donation-icon" />
        <span className="blood-group-badge">{donation.blood_group}</span>
      </div>
      <div className="donation-details">
        <p><strong>Date:</strong> {formattedDate}</p>
        <p><strong>Units:</strong> {donation.units}</p>
        <p><strong>Hospital:</strong> {donation.hospital_name}</p>
        {donation.recipient_name && (
          <p><strong>Recipient:</strong> {donation.recipient_name}</p>
        )}
      </div>
    </div>
  )
}

export default DonationCard

# Blood Donation Management System

A comprehensive, production-ready web application that facilitates blood donation management, connecting donors, recipients, hospitals, and administrators in a single platform.

## Features

### User Roles
1. **Admin** - System administration and monitoring
2. **Donor** - Register blood donations
3. **Recipient** - Request blood donations
4. **Hospital** - Manage blood inventory and process requests

### Core Features
- User authentication with JWT tokens
- Role-based access control
- Donor profile management with blood group tracking
- Blood request creation and tracking
- Hospital blood inventory management
- Admin dashboard with statistics and reports
- Real-time blood availability tracking
- Donation history tracking
- Request approval/rejection workflow

## Tech Stack

### Frontend
- React 18
- Vite (Build tool)
- React Router DOM v6
- Axios (HTTP client)
- React Icons
- Bootstrap 5 (CSS styling)

### Backend
- Python Flask
- Flask SQLAlchemy (ORM)
- Flask JWT Extended (Authentication)
- Flask CORS (Cross-Origin Resource Sharing)
- SQLite Database

### Deployment
- Frontend: Vercel
- Backend: Render

## Project Structure

```
blood-donation-management-system/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── Procfile
│   ├── runtime.txt
│   ├── .env.example
│   ├── database/
│   │   └── db.py
│   ├── models/
│   │   ├── user.py
│   │   ├── donor.py
│   │   ├── recipient.py
│   │   ├── hospital.py
│   │   ├── blood_request.py
│   │   ├── donation.py
│   │   ├── blood_inventory.py
│   │   └── __init__.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── donor.py
│   │   ├── recipient.py
│   │   ├── hospital.py
│   │   └── admin.py
│   ├── middleware/
│   │   ├── auth.py
│   │   └── admin_required.py
│   └── utils/
│       ├── validators.py
│       ├── helpers.py
│       └── response.py
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── .env.example
│   └── src/
│       ├── main.jsx
│       ├── App.jsx
│       ├── index.css
│       ├── components/
│       │   ├── Navbar.jsx
│       │   ├── Footer.jsx
│       │   └── PrivateRoute.jsx
│       ├── layouts/
│       │   └── MainLayout.jsx
│       ├── pages/
│       │   ├── Home.jsx
│       │   ├── Login.jsx
│       │   ├── Register.jsx
│       │   ├── donor/
│       │   │   └── Dashboard.jsx
│       │   ├── recipient/
│       │   │   └── Dashboard.jsx
│       │   ├── hospital/
│       │   │   └── Dashboard.jsx
│       │   └── admin/
│       │       └── Dashboard.jsx
│       ├── services/
│       │   ├── api.js
│       │   ├── authService.js
│       │   ├── donorService.js
│       │   ├── recipientService.js
│       │   ├── hospitalService.js
│       │   └── adminService.js
│       ├── context/
│       │   └── AuthContext.jsx
│       ├── hooks/
│       │   └── useAuth.js
│       └── utils/
│           ├── validation.js
│           └── storage.js
└── README.md
```

## Installation

### Prerequisites
- Python 3.9+
- Node.js 14+
- npm or yarn
- Git

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create .env file:
```bash
cp .env.example .env
```

5. Run the Flask app:
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create .env file:
```bash
cp .env.example .env
```

4. Start development server:
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile
- `GET /api/auth/verify-token` - Verify JWT token

### Donor Endpoints
- `POST /api/donor/register` - Register as donor
- `GET /api/donor/profile` - Get donor profile
- `PUT /api/donor/profile` - Update donor profile
- `PUT /api/donor/availability` - Update availability
- `GET /api/donor/donation-history` - Get donation history
- `GET /api/donor/search` - Search available donors

### Recipient Endpoints
- `POST /api/recipient/register` - Register as recipient
- `GET /api/recipient/profile` - Get recipient profile
- `PUT /api/recipient/profile` - Update recipient profile
- `POST /api/recipient/request-blood` - Request blood
- `GET /api/recipient/requests` - Get blood requests
- `GET /api/recipient/request/<id>` - Get request details
- `DELETE /api/recipient/request/<id>` - Cancel request

### Hospital Endpoints
- `POST /api/hospital/register` - Register as hospital
- `GET /api/hospital/profile` - Get hospital profile
- `PUT /api/hospital/profile` - Update hospital profile
- `GET /api/hospital/inventory` - Get blood inventory
- `PUT /api/hospital/inventory` - Update inventory
- `GET /api/hospital/requests` - Get blood requests
- `PUT /api/hospital/request/<id>/approve` - Approve request
- `PUT /api/hospital/request/<id>/reject` - Reject request
- `POST /api/hospital/donation` - Record donation

### Admin Endpoints
- `GET /api/admin/dashboard` - Get dashboard statistics
- `GET /api/admin/users` - Get all users
- `GET /api/admin/users/<id>` - Get user details
- `DELETE /api/admin/users/<id>` - Delete user
- `GET /api/admin/donors` - Get all donors
- `GET /api/admin/hospitals` - Get all hospitals
- `GET /api/admin/blood-requests` - Get all requests
- `DELETE /api/admin/blood-requests/<id>` - Delete request
- `GET /api/admin/inventory` - Get all inventory
- `GET /api/admin/donations` - Get all donations
- `GET /api/admin/reports` - Get system reports

## Database Schema

### users
- id (Primary Key)
- name
- email (Unique)
- password (Hashed)
- phone
- address
- role (admin, donor, recipient, hospital)
- created_at

### donors
- id (Primary Key)
- user_id (Foreign Key)
- blood_group
- age
- gender
- weight
- city
- state
- last_donation
- availability
- created_at

### recipients
- id (Primary Key)
- user_id (Foreign Key)
- blood_group
- city
- state
- created_at

### hospitals
- id (Primary Key)
- user_id (Foreign Key)
- name
- license_number (Unique)
- city
- state
- created_at

### blood_requests
- id (Primary Key)
- recipient_id (Foreign Key)
- hospital_id (Foreign Key)
- blood_group
- units
- status (pending, approved, rejected, completed)
- urgency (normal, urgent, critical)
- reason
- created_at
- updated_at

### donations
- id (Primary Key)
- donor_id (Foreign Key)
- recipient_id (Foreign Key)
- hospital_id (Foreign Key)
- blood_group
- units
- date

### blood_inventory
- id (Primary Key)
- hospital_id (Foreign Key)
- blood_group
- units
- updated_at

## Deployment

### Deploy Backend to Render

1. Push code to GitHub repository
2. Go to [render.com](https://render.com)
3. Create new Web Service
4. Connect GitHub repository
5. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:create_app()`
   - Add environment variables (JWT_SECRET_KEY, DATABASE_URL, etc.)
6. Deploy

### Deploy Frontend to Vercel

1. Push code to GitHub repository
2. Go to [vercel.com](https://vercel.com)
3. Import project from GitHub
4. Configure:
   - Framework: Vite
   - Build Command: `npm run build`
   - Output Directory: `dist`
5. Add environment variables (VITE_API_URL with backend URL)
6. Deploy

## Usage Guide

### For Donors
1. Register account as Donor
2. Complete donor profile with blood group, age, weight, etc.
3. Set availability status
4. View nearby blood requests
5. Track donation history

### For Recipients
1. Register account as Recipient
2. Complete recipient profile with blood group needed
3. Search for available blood by blood group
4. Create blood request to hospitals
5. Track request status

### For Hospitals
1. Register hospital account
2. Complete hospital profile with license number
3. Manage blood inventory by blood group
4. View incoming blood requests
5. Approve or reject requests
6. Record donations made

### For Admins
1. Login with admin account
2. Access dashboard with system statistics
3. Manage users, donors, hospitals
4. Monitor blood requests and inventory
5. Generate system reports

## Security Features

- Password hashing using Werkzeug
- JWT token-based authentication
- Role-based access control (RBAC)
- CORS configuration
- Server-side input validation
- SQL injection prevention through ORM
- Protected API endpoints
- Secure token verification

## Future Enhancements

- SMS/Email notifications for blood requests
- Blood drive scheduling
- Donor eligibility screening
- Advanced analytics and reporting
- Mobile app (React Native)
- Real-time notifications
- Blood compatibility matching algorithm
- Donor rewards program
- Integration with blood banks
- Video consultations

## Troubleshooting

### Backend Issues

**Flask not starting:**
- Ensure virtual environment is activated
- Check Python version (3.9+)
- Verify all dependencies are installed
- Check port 5000 is not in use

**Database errors:**
- Delete `blood_donation.db` to reset
- Check database permissions
- Verify SQLite installation

### Frontend Issues

**Vite not starting:**
- Delete `node_modules` and `package-lock.json`
- Run `npm install` again
- Check Node.js version (14+)

**API connection errors:**
- Verify backend is running on correct port
- Check CORS configuration in backend
- Verify API URL in frontend .env file

## Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create feature branch
3. Make changes and test
4. Submit pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: [Project Issues]
- Email: support@blooddonation.com

## Acknowledgments

- Built with React and Flask
- Styled with Bootstrap 5
- Icons from React Icons
- Deployment on Vercel and Render

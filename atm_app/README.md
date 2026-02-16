# Premier Bank ATM Web Application

A modern, feature-rich Flask-based ATM application with an attractive UI built with Bootstrap, animated backgrounds, and premium design elements.

## Features

- **User Authentication**: Login with secure PIN-based authentication
- **Account Dashboard**: View balance with animated display and glow effects
- **Withdraw & Deposit**: Perform transactions with confirmation modals
- **PIN Management**: Securely change your ATM PIN
- **Transaction History**: View complete transaction history with search filtering
- **Premium UI**: 
  - Animated particle background (tsparticles)
  - Smooth AOS animations
  - Glass morphism effects
  - Responsive Bootstrap design
  - Font Awesome icons

## Requirements

- Python 3.7+
- Flask
- Requests (optional, for future API integrations)

## Installation

### Option 1: Direct Installation

```bash
cd atm_app
pip install -r requirements.txt
python app.py
```

### Option 2: Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # macOS/Linux

pip install -r requirements.txt
python app.py
```

## Running the Application

```bash
cd d:\python pep\atm_app
python app.py
```

The app will start on `http://localhost:5000`

## Default Login Credentials

- **PIN**: `1234`

## Application Structure

```
atm_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html         # Base template with navbar & footer
│   ├── login.html        # Login page
│   ├── dashboard.html    # Main dashboard
│   └── transactions.html # Transaction history
└── static/
    └── css/
        └── style.css     # Custom styles & animations
```

## Default Account

- **Name**: Harish Sen
- **Account No**: 1234567890
- **Balance**: ₹500,000
- **PIN**: 1234
- **Mobile**: 9876543210

## Features

### Login Page
- Clean, centered PIN entry form
- Error alerts for incorrect PIN

### Dashboard
- **Account Balance**: Displays current balance with glow animation
- **Withdraw Funds**: Withdraw money (minimum ₹1,000, multiples of 100)
- **Deposit Funds**: Deposit any amount
- **Change PIN**: Update your security PIN with confirmation
- **Quick Actions**: 
  - View transaction history
  - Print account statement

### Transaction History
- Lists all past transactions
- Displays deposits, withdrawals, and PIN changes
- Color-coded icons (green for deposits, red for withdrawals)
- Transaction summary statistics
- Search and filter capabilities
- Print functionality

## Security Notes

- This is a demonstration application. In production:
  - Use proper database for user/account storage
  - Implement hashed password/PIN storage
  - Add SSL/TLS encryption
  - Use secure session management
  - Implement rate limiting for login attempts
  - Add audit logging

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Use different port
```

### Template Not Found
Ensure you run the app from the `atm_app` directory or that `FLASK_APP` environment variable is set correctly.

### CSS/JS Not Loading
Clear your browser cache (Ctrl+Shift+Delete) and refresh the page.

## Future Enhancements

- Multi-user accounts with persistent database
- Real transaction processing
- Email notifications
- Two-factor authentication (2FA)
- Mobile app version
- API integration for real banking services
- Charts and analytics for transaction history

## License

This is a demonstration project for educational purposes only.

---

**Version**: 1.0
**Last Updated**: February 2026

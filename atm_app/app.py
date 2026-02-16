from flask import Flask, render_template, request, redirect, session, url_for, flash, jsonify
import requests

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = "supersecretkey"
app.config['INTERNAL_API_KEY'] = 'SuperSecretKey123'   # MUST match your app

# ========== USER DATA ==========
HDFC_sen = {
    "name": "Harish Sen",
    "age": "25",
    "account_no": "1234567890",      # his account number
    "balance": 500000,
    "mobile_no": "9876543210",
    "ATM_pin": "1234"
}

transactions = []

# ========== DECORATOR ==========
def login_required(f):
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            flash("Please log in first.", "danger")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

# ========== ROUTES ==========
@app.route('/', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        pin = request.form.get("pin", "")
        if pin == HDFC_sen["ATM_pin"]:
            session["logged_in"] = True
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Incorrect PIN", "danger")
    return render_template("login.html")

@app.route('/dashboard')
@login_required
def dashboard():
    recent_txns = transactions[-5:][::-1]
    return render_template("dashboard.html",
                           balance=HDFC_sen["balance"],
                           transactions=recent_txns,
                           user=HDFC_sen)

@app.route('/withdraw', methods=["POST"])
@login_required
def withdraw():
    try:
        amount = int(request.form.get("amount", "0"))
    except ValueError:
        flash("Please enter a valid number.", "warning")
        return redirect(url_for("dashboard"))

    if amount >= 1000 and amount % 100 == 0:
        if amount <= HDFC_sen["balance"]:
            HDFC_sen["balance"] -= amount
            transactions.append(f"Withdrawn: ₹{amount:,}")
            flash("Please collect your cash.", "success")
        else:
            flash("Insufficient balance", "danger")
    else:
        flash("Minimum withdrawal is ₹1000 and amount must be multiple of 100", "warning")

    return redirect(url_for("dashboard"))

@app.route('/deposit', methods=["POST"])
@login_required
def deposit():
    try:
        amount = int(request.form.get("amount", "0"))
    except ValueError:
        flash("Please enter a valid number.", "warning")
        return redirect(url_for("dashboard"))

    if amount > 0:
        HDFC_sen["balance"] += amount
        transactions.append(f"Deposited: ₹{amount:,}")
        flash("Amount deposited successfully.", "success")
    else:
        flash("Invalid deposit amount", "warning")

    return redirect(url_for("dashboard"))

@app.route('/change_pin', methods=["POST"])
@login_required
def change_pin():
    new = request.form.get("new_pin", "")
    confirm = request.form.get("confirm_pin", "")
    if new == confirm and new.isdigit() and len(new) == 4:
        HDFC_sen["ATM_pin"] = new
        transactions.append("ATM PIN changed")
        flash("Your PIN has been changed successfully.", "success")
    else:
        flash("The pins do not match or PIN is invalid.", "warning")
    return redirect(url_for("dashboard"))

@app.route('/transactions')
@login_required
def view_transactions():
    return render_template("transactions.html", transactions=transactions, user=HDFC_sen)

# ========== INTER‑BANK TRANSFER ==========
@app.route('/transfer', methods=["POST"])
@login_required
def transfer():
    amount_str = request.form.get('amount')
    recipient_account = request.form.get('recipient_account')
    target_bank = request.form.get('target_bank')

    try:
        amount = float(amount_str)
        if amount <= 0:
            flash('Amount must be greater than zero.', 'warning')
            return redirect(url_for('dashboard'))
    except ValueError:
        flash('Invalid amount.', 'warning')
        return redirect(url_for('dashboard'))

    # 1. Check balance
    if amount > HDFC_sen['balance']:
        flash('Insufficient balance for transfer.', 'danger')
        return redirect(url_for('dashboard'))

    # 2. Internal transfer (to own bank) – not implemented
    if target_bank == 'app_b':
        flash('Internal transfers are not supported in this demo.', 'info')
        return redirect(url_for('dashboard'))

    # 3. External transfer to YOUR app
    elif target_bank == 'app_a':
        # 🔁 REPLACE THIS WITH YOUR PUBLIC URL
        your_api_url = 'https://yyyy.ngrok.io/api/credit'   # your ngrok URL
        # your_api_url = 'http://192.168.1.10:5000/api/credit'  # your LAN IP

        payload = {
            'account_no': recipient_account,
            'amount': amount,
            'api_key': app.config['INTERNAL_API_KEY']
        }

        try:
            response = requests.post(your_api_url, json=payload, timeout=5)
            if response.status_code == 200:
                HDFC_sen['balance'] -= amount
                transactions.append(f"Transferred ₹{amount:,.2f} to A/C {recipient_account}")
                flash(f'₹{amount:,.2f} transferred successfully.', 'success')
            else:
                error_msg = response.json().get('message', 'Unknown error')
                flash(f'Transfer failed: {error_msg}', 'danger')
        except requests.exceptions.RequestException as e:
            flash(f'Could not connect to friend’s bank. Error: {str(e)}', 'danger')

    return redirect(url_for('dashboard'))

# ========== API ENDPOINT (for you to call) ==========
@app.route('/api/credit', methods=['POST'])
def api_credit():
    data = request.get_json()
    provided_key = data.get('api_key')
    if provided_key != app.config['INTERNAL_API_KEY']:
        return jsonify({"message": "Unauthorized"}), 401

    account_no = data.get('account_no')
    amount = data.get('amount')

    if not account_no or not amount:
        return jsonify({"message": "Missing account_no or amount"}), 400

    try:
        amount = float(amount)
        if amount <= 0:
            return jsonify({"message": "Amount must be positive"}), 400
    except ValueError:
        return jsonify({"message": "Invalid amount"}), 400

    if account_no == HDFC_sen['account_no']:
        HDFC_sen['balance'] += amount
        transactions.append(f"Received ₹{amount:,.2f} from external transfer")
        return jsonify({"message": "Credit successful"}), 200
    else:
        return jsonify({"message": "Recipient account not found"}), 404

# ========== LOGOUT ==========
@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)   # different port if same machine
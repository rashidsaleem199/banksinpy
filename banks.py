import streamlit as st

# =========================
# Page Config (UI/UX)
# =========================
st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)

# =========================
# Bank Account Class
# =========================
class BankAccount:
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        return False


# =========================
# Bank Class
# =========================
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, acc_no, name, balance):
        if acc_no in self.accounts:
            return False
        self.accounts[acc_no] = BankAccount(acc_no, name, balance)
        return True

    def get_account(self, acc_no):
        return self.accounts.get(acc_no)

    def delete_account(self, acc_no):
        if acc_no in self.accounts:
            del self.accounts[acc_no]
            return True
        return False


# =========================
# Session State
# =========================
if "bank" not in st.session_state:
    st.session_state.bank = Bank()

bank = st.session_state.bank


# =========================
# Sidebar (UI)
# =========================
st.sidebar.title("🏦 Bank Menu")
menu = st.sidebar.radio(
    "Select an Option",
    (
        "➕ Create Account",
        "💰 Deposit",
        "💸 Withdraw",
        "📊 Check Balance",
        "❌ Delete Account"
    )
)

st.sidebar.markdown("---")
st.sidebar.info(
    "📘 **OOP Based Project**\n\n"
    "• Classes & Objects\n"
    "• Streamlit UI\n"
    "• Beginner Friendly"
)

# =========================
# Main Title
# =========================
st.markdown(
    "<h1 style='text-align:center;'>🏦 Bank Management System</h1>",
    unsafe_allow_html=True
)
st.markdown("<hr>", unsafe_allow_html=True)


# =========================
# Create Account
# =========================
if menu == "➕ Create Account":
    st.subheader("➕ Create New Account")

    col1, col2 = st.columns(2)
    with col1:
        acc_no = st.text_input("Account Number")
    with col2:
        name = st.text_input("Account Holder Name")

    balance = st.number_input("Initial Balance", min_value=0)

    if st.button("Create Account", use_container_width=True):
        if acc_no == "" or name == "":
            st.warning("⚠️ Please fill all fields")
        elif bank.create_account(acc_no, name, balance):
            st.success("✅ Account created successfully")
        else:
            st.error("❌ Account already exists")


# =========================
# Deposit
# =========================
elif menu == "💰 Deposit":
    st.subheader("💰 Deposit Amount")

    acc_no = st.text_input("Account Number")
    amount = st.number_input("Deposit Amount", min_value=1)

    if st.button("Deposit", use_container_width=True):
        account = bank.get_account(acc_no)
        if account:
            account.deposit(amount)
            st.success(f"✅ Deposit successful\n\n💵 New Balance: {account.balance}")
        else:
            st.error("❌ Account not found")


# =========================
# Withdraw
# =========================
elif menu == "💸 Withdraw":
    st.subheader("💸 Withdraw Amount")

    acc_no = st.text_input("Account Number")
    amount = st.number_input("Withdraw Amount", min_value=1)

    if st.button("Withdraw", use_container_width=True):
        account = bank.get_account(acc_no)
        if account:
            if account.withdraw(amount):
                st.success(f"✅ Withdrawal successful\n\n💵 New Balance: {account.balance}")
            else:
                st.error("❌ Insufficient balance")
        else:
            st.error("❌ Account not found")


# =========================
# Check Balance
# =========================
elif menu == "📊 Check Balance":
    st.subheader("📊 Account Balance")

    acc_no = st.text_input("Account Number")

    if st.button("Check Balance", use_container_width=True):
        account = bank.get_account(acc_no)
        if account:
            st.info(f"👤 Account Holder: **{account.holder_name}**")
            st.success(f"💵 Current Balance: **{account.balance}**")
        else:
            st.error("❌ Account not found")


# =========================
# Delete Account
# =========================
elif menu == "❌ Delete Account":
    st.subheader("❌ Delete Account")

    acc_no = st.text_input("Account Number")

    if st.button("Delete Account", use_container_width=True):
        if bank.delete_account(acc_no):
            st.success("✅ Account deleted successfully")
        else:
            st.error("❌ Account not found")

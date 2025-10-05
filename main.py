import requests
import os
from dotenv import load_dotenv
from pprint import pprint
from art import logo

# Docs: https://demo.lnbits.com/docs


#================ LOAD WALLET INFO ==================#
load_dotenv()

node_url = os.environ.get("NODE_URL")
wallet_id = os.environ.get("WALLET_ID")
lnbits_admin_key = os.environ.get("LNBITS_ADMIN_KEY")


#================ BUILD ENDPOINTS ==================#
headers = {"X-Api-Key": lnbits_admin_key}

balance_url = f"{node_url}/api/v1/wallet"
payments_url = f"{node_url}/api/v1/payments"


#================ WALLET FUNCTIONS ==================#
# Get Wallet Balance
def get_wallet_balance():
    response = requests.get(balance_url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        balance = data.get("balance")
        return balance
    else:
        error = f"Error: {response.status_code, response.text}"
        return error

# Receive payment
def get_invoice(amount):
    invoice_params = {
        "unit": "sat",
        "out": False,
        "amount": amount,
        "memo": "Hello lightning devs ;)"
    }
    response = requests.post(payments_url, headers=headers, json=invoice_params)

    if response.status_code == 201:
        data = response.json()
        bolt11 = data.get("bolt11")
        return bolt11
    else:
        error = f"Error: {response.status_code, response.text}"
        return error

# Send payment
def send_payment(invoice_string):
    payment_params = {
        "out": True,
        "bolt11": invoice_string
    }

    response = requests.post(payments_url, headers=headers,
                             json=payment_params)

    if response.status_code == 201:
        data = response.json()
        # Note: a successful payment means the payment sender receives the preimage from the receiver.
        preimage = data.get("preimage")
        return preimage
    else:
        error = f"Error: {response.status_code, response.text}"
        return error


# Get payment history
def get_payment_history():
    response = requests.get(payments_url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        return data
    else:
        error = f"Error: {response.status_code, response.text}"
        return error


#================ WALLET COMMAND LINE INTERFACE ==================#
keep_alive = True
print(logo)

while keep_alive:
    print("Welcome to LNBits Wallet!")
    print("=============================================")
    print("1. Get wallet balance")
    print("2. Get a payment invoice")
    print("3. Send a payment")
    print("4. View payment history")
    print("5. Exit")

    try:
        user_choice = int(input("Enter your choice: "))

        if user_choice == 1:
            wallet_balance = get_wallet_balance()
            print(f"Balance: {wallet_balance}")

        elif user_choice == 2:
            try:
                invoice_amount = input("Enter amount to receive in satoshis: ")
                bolt11 = get_invoice(invoice_amount)
                print(f"Here's your bolt11 invoice string: \n {bolt11}")

            except ValueError as e:
                print("Invalid entry. Enter an integer amount.")

        elif user_choice == 3:
            bolt11 = input("Enter the bolt11 to be paid: ")
            try:
                preimage = send_payment(bolt11)
                print(f"Payment sent! Preimage: {preimage}")
            except Exception as e:
                print(f"Error sending payment: {e}")

        elif user_choice == 4:
            payment_history = get_payment_history()
            print("=====PAYMENT HISTORY=====")
            pprint(payment_history)

        elif user_choice == 5:
            print("Bye.")
            keep_alive = False
        

    except ValueError as e:
        print("Invalid entry. Enter an integer 1 through 5....")



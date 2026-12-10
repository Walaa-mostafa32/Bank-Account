
import gradio as gr

class BankAccount:
    account_count = 0

    def __init__(self, name, email, balance):
        self.name = name
        self.email = email
        self._balance = balance

        BankAccount.account_count += 1

    def deposite(self, amount):
        if amount > 0:
            self._balance += amount
            return f"${amount} deposited successfully"
        else:
            return "Amount should be positive number"

    def withdraw(self, amount):
        if amount <= 0:
            return "Amount must be greater than 0"
        elif amount > self._balance:
            return "Not enough money"
        else:
            self._balance -= amount
            return f"${amount} withdrawn successfully"

    def display_account(self):
        return (
            "======= Account Information =======\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Balance: ${self.balance}\n"
            "==================================="
        )

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self._balance = value
        else:
            return "Balance should be positive"


accounts = []


# Create Account
def create_account(name, email, balance):

    if not name or not email:
        return "Enter all information", gr.Dropdown(choices=[]), str(BankAccount.account_count)

    if balance is None or balance < 0:
        choices = [(a.name, str(i)) for i, a in enumerate(accounts)]
        return "Invalid balance", gr.Dropdown(choices=choices), str(BankAccount.account_count)

    account = BankAccount(name, email, balance)
    accounts.append(account)

    choices = [
        (a.name, str(i))
        for i, a in enumerate(accounts)
    ]

    return (
        "Account created successfully!",
        gr.Dropdown(choices=choices, value=str(len(accounts)-1)),
        str(BankAccount.account_count)
    )


# Show Account
def show_account(choice):

    if choice is None:
        return "No account selected"

    account = accounts[int(choice)]
    return account.display_account()


# Deposit
def deposit_money(choice, amount):

    if choice is None:
        return "Select an account first"

    if amount is None:
        return "Enter an amount"

    account = accounts[int(choice)]
    return account.deposite(amount) + f"\nCurrent Balance: ${account.balance}"


# Withdraw
def withdraw_money(choice, amount):

    if choice is None:
        return "Select an account first"

    if amount is None:
        return "Enter an amount"

    account = accounts[int(choice)]
    return account.withdraw(amount) + f"\nCurrent Balance: ${account.balance}"


# Gradio Interface
with gr.Blocks(title="Bank Account System") as demo:

    gr.Markdown("# 🏦 Bank Account System")
    gr.Markdown("Manage your bank accounts easily!")

    with gr.Tab("Create Account"):

        name = gr.Textbox(label="Your Name")
        email = gr.Textbox(label="Email")
        balance = gr.Number(label="Initial Balance", value=0)

        create_btn = gr.Button("Create Account")

        create_msg = gr.Textbox(label="Status")

    with gr.Tab("Manage Account"):

        account_choice = gr.Dropdown(
            label="Select Account",
            choices=[]
        )

        show_btn = gr.Button("Show Account")

        account_info = gr.Textbox(
            label="Account Information",
            lines=5
        )

        show_btn.click(
            show_account,
            inputs=account_choice,
            outputs=account_info
        )

        gr.Markdown("### Deposit Money")

        deposit_amount = gr.Number(label="Amount")
        deposit_btn = gr.Button("Deposit")

        deposit_msg = gr.Textbox(label="Deposit Status")

        deposit_btn.click(
            deposit_money,
            inputs=[account_choice, deposit_amount],
            outputs=deposit_msg
        )

        gr.Markdown("### Withdraw Money")

        withdraw_amount = gr.Number(label="Amount")
        withdraw_btn = gr.Button("Withdraw")

        withdraw_msg = gr.Textbox(label="Withdraw Status")

        withdraw_btn.click(
            withdraw_money,
            inputs=[account_choice, withdraw_amount],
            outputs=withdraw_msg
        )

    count = gr.Textbox(label="Account Count", value="0")
    create_btn.click(
        create_account,
        inputs=[name, email, balance],
        outputs=[create_msg, account_choice, count]
    )



demo.launch(share=True)

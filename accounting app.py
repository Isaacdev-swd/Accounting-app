import datetime

class AccountingApp:

    def __init__(self):
        
        self.transactions = []
    
    def display_menu(self):
        
        print("\nAccounting Application Menu:")
        
        print("1. Record Income")
        
        print("2. Record Expense")
        
        print("3. View Balance")

        print("4. View Transaction History")

        print("5. Exit Application")
    
    def record_transaction(self, transaction_type):
        try:
            amount = float(input(f"Enter the amount for {transaction_type}: "))
            description = input("Enter a description: ")
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.transactions.append({
                "type": transaction_type,
                "amount": amount if transaction_type == "Income" else -amount,
                "description": description,
                "timestamp": timestamp
            })
            print(f"{transaction_type} recorded successfully!")
        except ValueError:
            print("Invalid amount. Please enter a numeric value.")
     
    def view_balance(self):
        return sum(transaction["amount"] for transaction in self.transactions)
    
    def view_transaction_history(self):
        if not self.transactions:
            print("No transactions recorded.")
            return
        
        print("\nTransaction History:")
        print(f"{'Type':<10} {'Amount':<10} {'Description':<30} {'Timestamp':<20}")
        print("-" * 75)
        for transaction in self.transactions:
            print(f"{transaction['type']:<10}{transaction['amount']:<15.2f}{transaction['description']:<30}{transaction['timestamp']}")
        
    def run(self):
        while True:
            self.display_menu()
            choice = input("\nSelect an option (1-5): ")
            if choice == '1':
                self.record_transaction("Income")  
            elif choice == '2':
                self.record_transaction("Expense")
            elif choice == '3':
                balance = self.view_balance()
                print(f"\nCurrent Balance: {balance:.2f}")
            elif choice == '4':
                self.view_transaction_history()
            elif choice == '5':
                print("Exiting the application. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    app = AccountingApp()
    app.run()

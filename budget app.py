# Budget App
class Category:
    def __init__(self, name):
        self.name = name
        # Initialize an empty ledger
        self.ledger = []
    # Deposit method
    def deposit(self, amount, description = ""):
        self.ledger.append({'amount': amount, 'description': description})
    # Withdraw method
    def withdraw(self, amount, description=""):
        # Check if funds are sufficient
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        else:    
            return False
    # Get balance method
    def get_balance(self):
        total_balance = 0
        for items in self.ledger:
            total_balance += items["amount"]
        return total_balance
    # Transfer method
    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False
    # Check funds method
    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True
    # String representation method
    def __str__(self):
        # creating the title line
        title = f"{self.name.center(30, '*')}\n" # 30 characters wide
        # creating the ledger items
        items = ""
        for item in self.ledger: # iterate through each item in the ledger
            desc = f"{item['description'][:23]:23}" # description max 23 chars
            amt = f"{item['amount']:>7.2f}" # amount right aligned, 2 decimal places
            items += f"{desc}{amt}\n" # add to items string
        # creating the total line
        total = f"Total: {self.get_balance()}"
        return title + items + total

    
## Create spend chart function
def create_spend_chart(categories):
    spent_amounts = [] # List to hold spent amounts per category
    for cat in categories:
        spent = 0
        for item in cat.ledger: # iterate through each item in the ledger
            if item["amount"] < 0: # if the amount is negative, it's a withdrawal
                spent += abs(item["amount"])
        spent_amounts.append(spent)
    # Calculate total spent
    total_spent = sum(spent_amounts)
    # Calculate percentages spent per category
    percentages = [(s / total_spent) * 100 // 10 * 10 for s in spent_amounts]
    # Build the chart string
    res = "Percentage spent by category\n"
    for i in range(100, -1, -10): # from 100 to 0 step -10
        res += f"{str(i).rjust(3)}| " # right align the percentage labels
        for p in percentages: # iterate through each percentage
            res += "o  " if p >= i else "   " # add 'o' or spaces
        res += "\n" 
    # Add the bottom line
    res += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    # Add category names vertically
    names = [cat.name for cat in categories]
    max_len = max(len(n) for n in names)
    # Iterate through each character index
    for i in range(max_len):
        res += "     " # 5 spaces to align under the bars
        for name in names:
            if i < len(name):
                res += name[i] + "  "  # add character and two spaces
            else:
                res += "   " # add spaces if name is shorter
        if i < max_len - 1: # avoid adding a new line at the end
            res += "\n" 
    # Return the final chart string
    return res

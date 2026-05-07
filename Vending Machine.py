# Vending Machine Python Program

class VendingMachine:
    def __init__(self):
        self.drinks = {
            1: {"name": "Cola", "price": 2.5, "stock": 5},
            2: {"name": "Water", "price": 1.0, "stock": 5},
            3: {"name": "Tea", "price": 1.5, "stock": 5},
            4: {"name": "Coffee", "price": 2.0, "stock": 5}
        }
        self.snacks = {
            1: {"name": "Chips", "price": 1.75, "stock": 5},
            2: {"name": "Chocolate", "price": 2.25, "stock": 5},
            3: {"name": "Nuts", "price": 1.5, "stock": 5},
            4: {"name": "Gum", "price": 0.5, "stock": 5}
        }
        # categories dictionary to help the program navigate the items
        self.categories = {
            "Drinks": self.drinks,
            "Snacks": self.snacks
        }

    def run(self):
        print("--- WELCOME! PLEASE PICK AN ITEM ---")
        
        # This loop prints the menu nicely for the user 
        for cat_name, items in self.categories.items():
            print(f"\n[{cat_name}]")
            for item_id, info in items.items():
                print(f"{cat_name[0]}{item_id}: {info['name']} - AED {info['price']:.2f} (Stock: {info['stock']})")

        # handling the user's input 
        try:
            user_choice = input("\nEnter code (e.g., D1 for Cola): ").upper()
            
            # if/else logic to pick the right category
            if user_choice.startswith("D"):
                current_cat = self.drinks
            else:
                current_cat = self.snacks
                
            # item selection based on code number
            code_number = int(user_choice[1:])
            selection = current_cat[code_number]
        except:
            print("That's not a valid code. Please try again.")
            return

        # if-item-is-out-of-stock alert 
        if selection["stock"] <= 0:
            print("Sorry, that item is out of stock right now!")
            return

        cost = selection["price"]
        cash_in = 0.0
        print(f"\nYou picked: {selection['name']} | Price: AED {cost:.2f}")
        
        # while loop until user has input sufficient payment
        while cash_in < cost:
            try:
                owing = cost - cash_in
                payment = float(input(f"Still owe: AED {owing:.2f}. Insert money: "))
                if payment > 0:
                    cash_in += payment
                else:
                    print("Please insert a valid amount.")
            except ValueError:
                print("Please enter numbers only.")

        selection["stock"] -= 1  
        change = round(cash_in - cost, 2)
        
        print(f"\nDispensing: {selection['name']}...") 
        print(f"Change returned: AED {change:.2f}") 

        receipt_choice = input("\nNeed a receipt? Press 1 for YES, any other key to skip: ")
        if receipt_choice == "1":
            print("\n" + "-"*20)
            print("      RECEIPT")
            print(f"Item: {selection['name']}")
            print(f"Paid: AED {cash_in:.2f}")
            print(f"Change: AED {change:.2f}")
            print("-"*20)

        print("\n*** ALERT: TRANSACTION COMPLETED. PLEASE TAKE YOUR ITEM! ***")

if __name__ == "__main__":
    vm = VendingMachine()
    vm.run()

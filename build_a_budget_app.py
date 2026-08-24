# category has a name parameter, ledger list attribute, 
#
#
import math
class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    
    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description})
    def withdraw(self, amount, description = ''):
        if self.check_funds(amount):
            self.ledger.append({'amount': (amount*-1), 'description': description})
            return True
        else:
            return False
    def get_balance(self):
        res = 0
        if self.ledger:
            for i in range(len(self.ledger)):
                res += self.ledger[i]['amount']
        return res
    def transfer(self, amount, Category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {Category.name}') 
            Category.deposit(amount, f'Transfer from {self.name}')
            return True
        else: 
            return False
    def check_funds (self, amount):
        if amount > self.get_balance():
            return False
        else: 
            return True
    def __str__ (self):
        item =(self.name.center(30, "*"))
        for entryindex in range(len(self.ledger)):
            item+=(f"\n{self.ledger[entryindex]['description'][:23]:<23}{self.ledger[entryindex]['amount']:>7.2f}")
        item += f"\nTotal: {self.get_balance():.2f}" 
        return item  

def create_spend_chart(categories):
    result =''
    wd_list =[]
    wd_total =0
    result +=('Percentage spent by category\n')
    for i in range(len(categories)):
        cur_wd_total = 0
        cur = categories[i].ledger
        for j in range(len(cur)):
            if cur[j]['amount'] < 0:
                cur_wd_total += -cur[j]['amount']
        wd_list.append(cur_wd_total)
        wd_total += cur_wd_total

    for i in range(len(wd_list)):
        percentage = (wd_list[i] / wd_total * 100) if wd_total > 0 else 0
        wd_list[i] = math.floor(percentage / 10) * 10
    for percent in range(100, -1, -10):
        line = f"{percent:>3}| "
        for i in range(len(wd_list)):
            if wd_list[i] >= percent:
                line += "o  "
            else:
                line += "   "
        result += line + "\n"
    
    result += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    max_length = max(len(category.name) for category in categories)

    for i in range(max_length):
        line = "     "
        for category in categories:
            if i < len(category.name):
                line += category.name[i] + "  "
            else:
                line += "   "
        if i < max_length - 1:
            line += "\n"
        result += line
    return result



food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')

clothing = Category('Clothing')
food.transfer(50, clothing)

print(food)
print(create_spend_chart([food, clothing]))

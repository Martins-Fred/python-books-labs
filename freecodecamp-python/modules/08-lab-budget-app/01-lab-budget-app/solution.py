class Category:

    def __init__(self, name):
        self.name = name
        self.ledger = []
        self.balance = 0
        self.spent = 0

    def __str__(self):
        first_line = f'{self.name.center(30, "*")}\n'
        lines = ''
        total = f'Total: {format(self.balance, ".2f")}'

        for n in range(len(self.ledger)):
            descr = self.ledger[n]["description"][:23]
            am = format(float(self.ledger[n]["amount"]), ".2f")[:7]
            lines += f'{descr:<23}{am:>7}\n'

        return f'{first_line}{lines}{total}'

    def deposit(self, amount, description=''):
        self.ledger.append({
            'amount': float(amount),
            'description': description
        })
        self.balance += float(amount)

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({
                'amount': -float(amount),
                'description': description
            })
            self.balance -= float(amount)
            self.spent += float(amount)
            return True
        else:
            return False

    def get_balance(self):
        return self.balance

    def transfer(self, amount, category):
        if self.check_funds(amount):
            # withdraw
            self.ledger.append({
                'amount': -float(amount),
                'description': f'Transfer to {category.name}'
            })
            self.balance -= float(amount)
            self.spent += float(amount)

            # deposit
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False

    def check_funds(self, amount):
        if float(amount) > self.balance:
            return False
        else:
            return True


def create_spend_chart(categories):
    # Step 1: Calculate total spending
    total_spent = sum(category.spent for category in categories)

    # Step 2: Calculate each category's percentage
    percentages = [int((category.spent / total_spent * 100) // 10) * 10 if total_spent else 0 for category in categories]

    # Step 3: Start building the chart
    chart_lines = ["Percentage spent by category"]

    # Step 4: Draw bars from 100% down to 0%
    for level in range(100, -1, -10):
        line = f"{level:>3}| "

        for percentage in percentages:
            if percentage >= level:
                line += "o  "
            else:
                line += "   "

        chart_lines.append(line)

    # Step 5: Draw the horizontal separator
    separator = "    " + "-" * (len(categories) * 3 + 1)
    chart_lines.append(separator)

    # Step 6: Find the longest category name
    max_name_length = max(
        (len(category.name) for category in categories),
        default=0
    )

    # Step 7: Print category names vertically
    for i in range(max_name_length):
        label_line = "     "

        for c in categories:
            if i < len(c.name):
                label_line += c.name[i]
            else:
                label_line += " "

            label_line += "  "

        chart_lines.append(label_line)

    # Step 8: Join all lines and return the chart
    return "\n".join(chart_lines)

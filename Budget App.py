class Category:
    def __init__(self,categories):
        self.categories = categories
        self.balance = 0.00
        self.spending = 0.00
        self.ledger = []
        self.details = ''
        self.details += (((30 - len(self.categories)) // 2) * '*') + str(self.categories) + ('*' * (30 - ((30 - len(self.categories)) // 2) - len(self.categories)))
        self.details += f'\nTotal: {self.balance}'
        

    def deposit(self, amount = 0.00, description = ''):
        self.details = self.details.replace(f'\nTotal: {self.balance}','')
        self.balance += amount
        self.ledger.append({'amount': amount, 'description': description})
        # if 'initial deposit' not in self.details and description == 'deposit':
        #     description = 'initial deposit'
        amount = format(amount, ".2f")
        if len(description) > 23:
           self.details += '\n' + description[0:23] + ' ' + amount[0:7] 
        else:
            self.details += '\n' + description[0:23] + ((30 - len(description) - len(str(amount))) * ' ') + amount[0:7]

        self.details += f'\nTotal: {self.balance}'


    def withdraw(self, amount = 0.00, description = ''):
        if amount < self.balance:
            self.details = self.details.replace(f'\nTotal: {self.balance}','')
            self.balance -= amount
            self.spending += amount
            amount = amount * (-1)
            self.ledger.append({'amount': amount, 'description': description})
            amount = format(amount, ".2f")
            if len(description) > 23:
               self.details += '\n' + description[0:23] + ' ' + amount[0:7] 
            else:
                self.details += '\n' + description[0:23] + ((30 - len(description) - len(str(amount))) * ' ')  + amount[0:7]
            self.details += f'\nTotal: {self.balance}'
            return True
        else:
            return False


    def transfer(self,amount = 0.00, transfer_to = ''):
        if amount < self.balance:
            self.withdraw(amount,f'Transfer to {transfer_to.categories}')
            transfer_to.deposit(amount,f'Transfer from {self.categories}')
            return True
        else:
            return False

    def get_balance(self):
        return self.balance

    def check_funds(self,amount=0.00):
        if amount <= self.balance:
            return True
        elif amount > self.balance:
            return False

    def __str__(self):
        return self.details


def create_spend_chart(ctg):
    ctgname = []
    ctgname2 = []
    step = []
    calculated = []
    chart = ['Percentage spent by category']
    total_spending = 0
    h = 110
    for i in range(len(ctg)):
        total_spending += ctg[i].spending
    for i in range(len(ctg)):
        ctgname.append(ctg[i].categories)
        calculated.append((ctg[i].spending / total_spending) * 100)
    for i in range(len(ctgname)):
        step.append(len(ctgname[i]))
    step = max(step)
    for ctg in ctgname:
        if len(ctg) < step:
            ctg = ctg + (' '* (step-len(ctg)))
            ctgname2.append(ctg)
        else:
            ctgname2.append(ctg)

    for i in range(11):
        h -= 10
        p = (' '*(3-len(str(h)))) + str(h) + '|'
        p += ' '
        for c in range(len(calculated)):
            if calculated[c] < h:
                p += '   '
            elif calculated[c] >= h:
                p +=  'o  '
        chart.append(p)

    chart.append('    ' + ('-' * (len(calculated)*3)) + '-')

    for s in range(step):
        c = ''
        for i in range(len(ctgname2)):
            if i == 0:
                c += '     '
            c += ctgname2[i][s] + '  '
        chart.append(c)

    chart = "\n".join(chart)
    print(chart)
    return chart
class ExpenseSharing:
    def __init__(self,friends):
        self.friends=friends
        self.expense={friend:0 for friend in friends}
    def add_expense(self,payer,amount,participants):
        split_amount=amount/len(participants)
        for participant in participants:
           if participant!=payer:
            self.expense[participant] += split_amount
        self.expense[payer] -= split_amount*(len(participants)-1)
    def calculate_settlement(self):
        creditors=[]
        debitors=[]
        for friend,balance in self.expense.items():
            if balance>0:
                creditors.append((friend,balance))
            elif balance<0:
                debitors.append((friend,-balance))
        while debitors and creditors:
            debtor,debt_amt=debitors.pop()
            credtor,credt_amt=creditors.pop()

            payment=min(debt_amt,credt_amt)

            print(f"{debtor} owes {credtor} : rs{payment:.2f}")

            if debt_amt > payment:
                debitors.append((debtor,debt_amt -payment))
            if credt_amt> payment:
                creditors.append((credtor,credt_amt - payment))
            
        
        
    
    
if __name__=="__main__":
    friends=input("enter the names seperated by commas:").split(",")
    friends=[friend.strip() for friend in friends]
    expense_sharing=ExpenseSharing(friends)
    while True:
        payer=input("enter the name of the payer:")
        if payer.lower()=="done":
            break
        amount=float(input("enter the amount:"))
        participants=input("enter the name of the participants:").split(",")
        participants=[participant.strip() for participant in participants]
        expense_sharing.add_expense(payer,amount,participants)
    expense_sharing.calculate_settlement()

   
       


        
class Transaction:
    def __init__(self,type,description,amount,date=None,id=None):
        if type not in ['revenue','expense']:
            raise ValueError("Type must be 'revenue' or 'expense'")
        if not isinstance(amount,(int,float)) or amount <= 0:
            raise ValueError("Amount must be a positive number")
        self.type = type
        self.description = description
        self.amount = float(amount)
        self.date = date
        self.id = id
    def __repr__(self):
        return(f"Transaction(type={self.type}, description={self.description}, amount={self.amount}, date={self.date}, id={self.id})")
    def display(self):
        symbol = '+' if self.type == 'revenue' else '-'
        return f"[{self.date}] {symbol}${self.amount:10.2f}: {self.description}"
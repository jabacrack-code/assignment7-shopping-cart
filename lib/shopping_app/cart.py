class Cart:
    from item_manager import show_items
    from ownable import set_owner

    def __init__(self, owner):
        self.set_owner(owner)
        self.items = []

    def items_list(self):
        return self.items

    def add(self, item):
        self.items.append(item)

    def total_amount(self):
        price_list = []
        for item in self.items:
            price_list.append(item.price)
        return sum(price_list)

    def check_out(self):
        if self.owner.wallet.balance < self.total_amount():
            return
        
        for item in self.items:
            # Transfer purchase price from cart owner's wallet to item owner's wallet
            item.owner.wallet.deposit(self.owner.wallet.withdraw(item.price))
            # Transfer ownership to cart owner
            item.set_owner(self.owner)
        
        # Clear the cart
        self.items = []

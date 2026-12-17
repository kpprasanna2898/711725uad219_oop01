class Member:
    def __init__(self, name, max_books):
        self.name = name
        self.max_books = max_books
        self.borrowed_items = []

    def borrow(self, item):
        if len(self.borrowed_items) < self.max_books:
            self.borrowed_items.append(item)
            return True
        return False

    def give_back(self, item):
        if item in self.borrowed_items:
            self.borrowed_items.remove(item)
            return True
        return False
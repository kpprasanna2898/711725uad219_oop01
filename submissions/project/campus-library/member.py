class Member:
    def __init__(self, name, max_books):
        self.name = name
        self.max_books = max_books
        self._books = []

    @property
    def books(self):
        return self._books

    def can_borrow(self):
        return len(self._books) < self.max_books

    def record(self, item):
        self._books.append(item)

    def borrow(self, item):
        if self.can_borrow():
            self.record(item)
            return True
        return False

    def give_back(self, item):
        if item in self._books:
            self._books.remove(item)
            item.give_back()
            return True
        return False
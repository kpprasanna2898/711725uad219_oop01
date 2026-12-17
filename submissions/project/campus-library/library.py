def __len__(self):
    return len(self.items)

def __contains__(self, title):
    return any(item.title == title for item in self.items)

def __iter__(self):
    return iter(self.items)
class Item:
    def __init__(self, object):
        if object is None:
           raise ValueError("Empty list not allowed")
        self._object = object 
        self._next = None
        self._prev = None

    def object(self):
        return self._object
    
    def next(self):
        if self._next !=None:
            return self._next
        return self

    def prev(self):
        if self._prev != None:
            return self._prev
        return self

    def first(self):
        iter = self
        while True:
            if iter._prev == None:
                break
            iter = iter._prev
        return iter

    def last(self):
        iter = self
        while True:
            if iter._next == None:
                break
            iter = iter._next
        return iter
    
    def append(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else
            last = self.last()
            newItem = Item(object)
            newItem._prev = last
            last._next = newItem
        return newItem

    def prepend(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else
            first = self.first()
            newItem = Item(object)
            newItem._next = first
            first._prev = newItem
        return newItem

    def insertAfter(self, obj):
        newItem = Item(obj)
        if self._next != None:
            newItem._prev = self
            newItem._next = self._next
            self._next._prev = newItem
            self._next = newItem
        else:
            newItem._prev = self
            self._next = newItem
        return newItem

    def insertBefore(self, obj):
        newItem = Item(obj)
        if self._prev != None:
            newItem._next = self
            newItem._prev = self._prev
            self._prev._next = newItem
            self._prev = newItem
        else:
            newItem._next = self
            self._prev = newItem
        return newItem

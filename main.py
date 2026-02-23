class Movie:
    def __init__(self, title, rating, year):
        self.title = title
        self.rating = rating
        self.year = year
        self.rating_index = RATINGS.index(self.rating)

    def __eq__(self, other):
        return self.rating_index == other.rating_index and self.year == other.year 
    
    def __gt__(self, other):
        if self.rating_index == other.rating_index:
            return self.year > other.year
        
        return self.rating_index > other.rating_index
    
    def __lt__(self, other):
        if self.rating_index < other.rating_index:
            return True
        elif self.rating_index == other.rating_index:
            return self.year < other.year
        else:
            return False
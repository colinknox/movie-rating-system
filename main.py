RATINGS = ["G", "PG", "PG-13", "R"]

class Movie:
    def __init__(self, title, rating, year):
        self.title = title
        self.rating = rating
        self.year = year
        self.rating_index = RATINGS.index(self.rating)



# starship_troopers = Movie("Starship Troopers", "R", 1997)

# print(f"DEBUG: Title = {starship_troopers.title}")
# print(f"DEBUG: Rating = {starship_troopers.rating}")
# print(f"DEBUG: Year = {starship_troopers.year}")
# print(f"DEBUG: Rating index = {starship_troopers.rating_index}")
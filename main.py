RATINGS = ["G", "PG", "PG-13", "R"]

class Movie:
    def __init__(self, title, rating, year):
        self.title = title
        self.rating = rating
        self.year = year
        self.rating_index = RATINGS.index(self.rating)

    def __eq__(self, other):
        return self.rating_index == other.rating_index
    
    def __gt__(self, other):
        if self.rating_index == other.rating_index:
            return self.year > other.year
        
        return self.rating_index > other.rating_index



starship_troopers = Movie("Starship Troopers", "R", 1997)
kung_fu_panda = Movie("Kung Fu Panda", "PG", 2008)
everything_everywhere_all_at_once = Movie("Everything Everywhere All at Once", "R", 2022)


print(f"DEBUG: S.T. higher rating than E.E.A.A.O. = {starship_troopers > everything_everywhere_all_at_once}")
print(f"DEBUG: E.E.A.A.O. higher rating than S.T. = {everything_everywhere_all_at_once > starship_troopers}")
# print(f"DEBUG: S.T. higher rating than K.F.P. = {starship_troopers > kung_fu_panda}")
# print(f"DEBUG: K.F.P. higher rating than S.T. = {kung_fu_panda > starship_troopers}")

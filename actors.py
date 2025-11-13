# by Kami Bigdely
# REFACTORED:
# 1. Extracted an 'Actor' class to hold the related data, eliminating
#    the parallel lists and "magic index" 'i'.
# 2. Moved the logic (checking birth year, printing details, sending email)
#    into methods within the 'Actor' class.

class Actor:
    def __init__(self, first_name, last_name, birth_year, movies, email):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.movies = movies
        self.email = email

    def is_born_after(self, year):
        """Checks if the actor was born after a given year."""
        return self.birth_year > year

    def display(self):
        """Prints the actor's details."""
        print(f"{self.first_name.capitalize()} {self.last_name.capitalize()}")
        print('Movies Played: ', ', '.join(self.movies))

    def send_hiring_email(self):
        """Sends a hiring email to the actor."""
        # This logic was moved from the global scope into the class
        print("Hiring email sent to:", self.email)

# --- Main Logic ---

# 1. The data is now a clean list of 'Actor' objects
actors = [
    Actor(
        first_name='elizabeth',
        last_name='debicki',
        birth_year=1990,
        movies=['Tenet', 'Vita & Virgina', 'Guardians of the Galexy', 'The Great Gatsby'],
        email='deb@makeschool.com'
    ),
    Actor(
        first_name='Jim',
        last_name='Carrey',
        birth_year=1962,
        movies=['Ace Ventura', 'The Mask', 'Dubm and Dumber', 'The Truman Show', 'Yes Man'],
        email='jim@makeschool.com'
    )
]

# 2. The main loop is now simple, readable, and calls methods on the objects
hiring_threshold_year = 1985
print(f"--- Finding actors born after {hiring_threshold_year} ---")

for actor in actors:
    if actor.is_born_after(hiring_threshold_year):
        actor.display()
        actor.send_hiring_email()
        print("---")
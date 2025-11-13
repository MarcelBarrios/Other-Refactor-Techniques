# by Kami Bigdely
# REFACTORED:
# 1. Extracted a 'CookingProcess' class to hold the related data
#    (time, temp, pressure) and the logic that uses it.
# 2. Moved the cooking constants (WELL_DONE, MEDIUM) into the class.
# 3. Moved the related functions (get_cooking_progress, is_well_done, etc.)
#    into the class as methods (using the 'Move Method' technique).

class CookingProcess:
    # Constants are now part of the class
    WELL_DONE = 3000
    MEDIUM = 2500
    COOKED_CONSTANT = 0.05

    def __init__(self, time, temperature, pressure, desired_state):
        self.time = time
        self.temperature = temperature
        self.pressure = pressure
        self.desired_state = desired_state
        self.cooking_progress = 0
        # Calculate progress upon initialization
        self._calculate_cooking_progress()

    def _calculate_cooking_progress(self):
        """Internal method to calculate and store the cooking progress."""
        self.cooking_progress = (self.time * self.temperature *
                                 self.pressure * self.COOKED_CONSTANT)

    def is_well_done(self):
        """Checks if the 'well-done' criteria are met."""
        return (self.desired_state == 'well-done' and
                self.cooking_progress >= self.WELL_DONE)

    def is_medium(self):
        """Checks if the 'medium' criteria are met."""
        return (self.desired_state == 'medium' and
                self.cooking_progress >= self.MEDIUM)

    def is_criteria_satisfied(self):
        """Checks if either 'well-done' or 'medium' criteria are met."""
        return self.is_well_done() or self.is_medium()


# --- Main script ---
# The logic is now much cleaner:
# 1. We instantiate the object with its data.
# 2. We call a method on the object.

time = 30 # [min]
temp = 103 # [celcius]
pressure = 20 # [psi]
desired_state = 'well-done'

# Create an instance of our new class
cooking_job = CookingProcess(time, temp, pressure, desired_state)

if cooking_job.is_criteria_satisfied():
    print('cooking is done.')
else:
    print('ongoing cooking.')

# We can easily check another state
desired_state_2 = 'medium'
cooking_job_2 = CookingProcess(time, temp, pressure, desired_static)

if cooking_job_2.is_criteria_satisfied():
    print('cooking is done.')
else:
    print('ongoing cooking.')
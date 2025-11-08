import random

# ============ vvv DO NOT EDIT LOCK CODE vvv =====================
class Lock:
    def __init__(self):
        self.password = []
        complexity = 4 # this controls how many letters long the password is
        for i in range(complexity): # loop complexity (4) number of times
            random_int = random.randint(0, 25) # this is a random number between 0 and 25
            random_letter = chr(ord('a') + random_int) # shift the letter 'a' by the random number, aka, random letter
            self.password.append(random_letter) # add it to the password list

    def unlock(self, entered_password :  list[str]):
        if len(self.password) != len(entered_password): # if the entered password is the wrong length, it's wrong!
            print("INVALID PASSWORD:", entered_password)
            return False
        for i in range(len(self.password)): # check each letter of the password
            if entered_password[i] != self.password[i]: # if the letters don't match, it's wrong!
                print("INVALID PASSWORD:", entered_password)
                return False
        print("PASSWORD ACCEPTED") # nothing marked it as wrong, so it's true!
        return True
# ============ ^^^ DO NOT EDIT LOCK CODE ^^^ =====================

# You complete this assignment by writing code here that unlocks the Lock
lock = Lock()
my_attempt = ['a', 'b', 'c', 'd']
lock.unlock(my_attempt)


# HINT: Use a for loop to try every letter!
# HINT: Use nested for loops to try every combination!
# TODO: Your code must STOP when it gets it right.
#  HINT: unlock() returns TRUE if it worked. You could store it and check.
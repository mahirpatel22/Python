class BankAccount:

    def __init__(self):
        # This function runs automatically when we create an object.
        # It stores the real balance inside the object.
        self._balance = 5000

    # --------------------------------------------------------
    # @property = GETTER (Read)
    #
    # This decorator allows us to read the balance like a
    # normal variable.
    #
    # Instead of writing:
    #     account.balance()
    #
    # We can simply write:
    #     account.balance
    #
    # Whenever Python sees:
    #     account.balance
    #
    # It automatically calls this function.
    # --------------------------------------------------------
    @property
    def balance(self):

        # Return the real balance stored in _balance.
        return self._balance

    # --------------------------------------------------------
    # @balance.setter = SETTER (Write)
    #
    # This decorator allows us to change the balance safely.
    #
    # Whenever Python sees:
    #     account.balance = value
    #
    # It DOES NOT directly change _balance.
    #
    # Instead, Python automatically calls this setter function.
    #
    # The new value is stored in the parameter "money".
    # --------------------------------------------------------
    @balance.setter
    def balance(self, money):

        # Check whether the new balance is valid.
        if money < 0:

            # If the balance is negative,
            # do not update the real balance.
            print("❌ Balance cannot be negative!")

        else:

            # If the value is valid,
            # update the real balance.
            self._balance = money


# --------------------------------------------------------
# Create an object.
#
# Python automatically calls __init__()
#
# Current value:
# _balance = 5000
# --------------------------------------------------------
account = BankAccount()


# --------------------------------------------------------
# Reading the balance
#
# We write:
#     account.balance
#
# Python secretly does:
#     account.balance()   <-- Getter
#
# Getter returns:
#     self._balance
#
# Output:
# 5000
# --------------------------------------------------------
print(account.balance)


# --------------------------------------------------------
# Changing the balance
#
# We write:
#     account.balance = 8000
#
# Python secretly calls:
#     Setter
#
# money = 8000
#
# Check:
# Is money < 0 ?
#
# No
#
# Update:
# self._balance = 8000
# --------------------------------------------------------
account.balance = 8000


# --------------------------------------------------------
# Reading again
#
# Getter runs automatically.
#
# Returns:
# 8000
# --------------------------------------------------------
print(account.balance)


# --------------------------------------------------------
# Trying to set a negative balance
#
# We write:
#     account.balance = -100
#
# Python secretly calls the setter.
#
# money = -100
#
# Check:
# Is money < 0 ?
#
# Yes
#
# Print an error.
#
# Do NOT update _balance.
#
# _balance is still:
# 8000
# --------------------------------------------------------
account.balance = -100


# --------------------------------------------------------
# Read one last time.
#
# Getter returns the real balance.
#
# Output:
# 8000
#
# This proves the setter protected the data.
# --------------------------------------------------------
print(account.balance)
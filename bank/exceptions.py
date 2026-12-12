class InvalidAmountError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


class AccountNotFoundError(Exception):
    pass

class AccountAlreadyExistsError(Exception):
    pass

class TransactionsNotFoundError(Exception):
    pass
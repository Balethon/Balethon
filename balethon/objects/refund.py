from . import Object


class Refund(Object):

    def __init__(
            self,
            id: str = None,
            user_id: int = None,
            amount: int = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.id: str = id
        self.user_id: int = user_id
        self.amount: int = amount

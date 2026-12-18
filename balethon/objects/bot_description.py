from . import Object


class BotDescription(Object):

    def __init__(
            self,
            description: str,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.description: str = description

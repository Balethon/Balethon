from . import Object


class BotName(Object):

    def __init__(
            self,
            name: str,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.name: str = name

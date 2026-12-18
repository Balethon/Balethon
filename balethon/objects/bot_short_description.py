from . import Object


class BotShortDescription(Object):

    def __init__(
            self,
            short_description: str,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.short_description: str = short_description

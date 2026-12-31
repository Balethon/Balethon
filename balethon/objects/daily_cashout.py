from . import Object


class DailyCashout(Object):

    def __init__(
            self,
            enabled: bool = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.enabled: bool = enabled

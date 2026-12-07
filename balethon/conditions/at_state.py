from .condition import Condition
from ..objects import Message, CallbackQuery
from ..states import State


class AtState(Condition):
    def __init__(self, state, state_machine=None):
        super().__init__(can_process=(Message, CallbackQuery))
        self.state = str(state) if isinstance(state, State) else state
        self.state_machine = state_machine

    async def process(self, client, event) -> bool:
        if not event.author:
            return False
        if self.state_machine is None:
            return event.author.get_state() == self.state

        current_state = self.state_machine[event.author.id]
        if isinstance(current_state, State):
            current_state = str(current_state)

        return current_state == self.state

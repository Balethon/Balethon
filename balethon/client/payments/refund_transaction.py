import balethon
from ...objects import Refund


class RefundTransaction:

    async def refund_transaction(
            self: "balethon.Client",
            user_id: int,
            transaction_id: str,
            amount: int = None
    ) -> Refund:
        return await self.auto_execute("refundTransaction", locals())

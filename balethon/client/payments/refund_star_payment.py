import balethon


class RefundStarPayment:

    async def refund_star_payment(
            self: "balethon.Client",
            user_id: int,
            telegram_payment_charge_id: str
    ) -> bool:
        return await self.auto_execute("refundStarPayment", locals())

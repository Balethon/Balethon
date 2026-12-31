from .answer_pre_checkout_query import AnswerPreCheckoutQuery
from .create_invoice_link import CreateInvoiceLink
from .get_wallet_balance import GetWalletBalance
from .get_wallet_transactions import GetWalletTransactions
from .inquire_settlement import InquireSettlement
from .inquire_transacion import InquireTransaction
from .refund_star_payment import RefundStarPayment
from .refund_transaction import RefundTransaction
from .send_invoice import SendInvoice
from .set_daily_cashout import SetDailyCashout
from .settlement import Settlement


class Payments(
    AnswerPreCheckoutQuery,
    CreateInvoiceLink,
    GetWalletBalance,
    GetWalletTransactions,
    InquireSettlement,
    InquireTransaction,
    RefundStarPayment,
    RefundTransaction,
    SendInvoice,
    SetDailyCashout,
    Settlement
):
    pass

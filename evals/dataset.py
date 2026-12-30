
from typing import Literal, TypedDict


class EvaluationCase(TypedDict):
    question: str
    expected_answer: str
    expected_document_ids: list[str]
    category: Literal["supported", "unsupported"]


EVALUATION_DATASET: list[EvaluationCase] = [
    # Account management
    {
        "question": "How can I open a DemoBank account?",
        "expected_answer": "Apply through the official mobile app and complete identity verification.",
        "expected_document_ids": ["DB-ACCOUNT-001"],
        "category": "supported",
    },
    {
        "question": "How do I change my personal details?",
        "expected_answer": "Update eligible personal information through the app; additional verification may be required.",
        "expected_document_ids": ["DB-ACCOUNT-001"],
        "category": "supported",
    },
    {
        "question": "How can I close my DemoBank account?",
        "expected_answer": "Contact official support, settle pending obligations, and transfer or withdraw the remaining balance.",
        "expected_document_ids": ["DB-ACCOUNT-001"],
        "category": "supported",
    },

    # Account security
    {
        "question": "How can I protect my online banking account?",
        "expected_answer": "Use strong unique passwords and protect your login credentials.",
        "expected_document_ids": ["DB-SEC-001", "DB-DIGITAL-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if I receive an unexpected OTP?",
        "expected_answer": "Never share or approve an unexpected OTP and contact official support.",
        "expected_document_ids": ["DB-SEC-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if someone accesses my account without permission?",
        "expected_answer": "Contact support immediately and report suspected unauthorized access.",
        "expected_document_ids": ["DB-SEC-001", "DB-DIGITAL-001"],
        "category": "supported",
    },

    # ATM
    {
        "question": "What is the daily ATM withdrawal limit?",
        "expected_answer": "The daily ATM withdrawal limit is ₹25,000.",
        "expected_document_ids": ["DB-ATM-001", "DB-LIMITS-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if an ATM debits my account but doesn't dispense cash?",
        "expected_answer": "Report the issue to support with the transaction details and ATM location; reversal may take up to 5 business days.",
        "expected_document_ids": ["DB-ATM-001", "DB-REFUND-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if an ATM swallows my debit card?",
        "expected_answer": "Contact support immediately and request that the card be blocked.",
        "expected_document_ids": ["DB-ATM-001", "DB-CARD-002"],
        "category": "supported",
    },

    # Card delivery
    {
        "question": "How long does it take to receive my debit card?",
        "expected_answer": "Physical debit cards arrive within 5–7 business days after the order is confirmed.",
        "expected_document_ids": ["DB-CARD-001"],
        "category": "supported",
    },
    {
        "question": "My debit card hasn't arrived after seven business days. What should I do?",
        "expected_answer": "Check the tracking information in the app and contact support for an investigation.",
        "expected_document_ids": ["DB-CARD-001"],
        "category": "supported",
    },
    {
        "question": "Will I be charged for replacing a card lost during delivery?",
        "expected_answer": "A replacement card confirmed lost during delivery has no additional delivery charge.",
        "expected_document_ids": ["DB-CARD-001", "DB-CARD-002"],
        "category": "supported",
    },

    # Card payments
    {
        "question": "Why is my debit card payment being declined?",
        "expected_answer": "Possible reasons include insufficient balance, incorrect details, security restrictions, expiration, or transaction limits.",
        "expected_document_ids": ["DB-CARD-003", "DB-LIMITS-001"],
        "category": "supported",
    },
    {
        "question": "Can I use my DemoBank card for international payments?",
        "expected_answer": "International payments are subject to eligibility, security checks, and merchant or terminal support.",
        "expected_document_ids": ["DB-CARD-003", "DB-FEES-001"],
        "category": "supported",
    },
    {
        "question": "My card payment is still pending. What should I do?",
        "expected_answer": "Check the transaction in the app and contact support if it remains pending for more than 5 business days.",
        "expected_document_ids": ["DB-CARD-003", "DB-REFUND-001"],
        "category": "supported",
    },

    # Card security
    {
        "question": "What should I do if my debit card is lost?",
        "expected_answer": "Report the lost card immediately through the app or verified support and block it.",
        "expected_document_ids": ["DB-CARD-002"],
        "category": "supported",
    },
    {
        "question": "Can I temporarily block my debit card?",
        "expected_answer": "Yes, you can temporarily block your card through the app.",
        "expected_document_ids": ["DB-CARD-002"],
        "category": "supported",
    },
    {
        "question": "How do I change my debit card PIN?",
        "expected_answer": "Change your PIN through a supported ATM or the app.",
        "expected_document_ids": ["DB-CARD-002"],
        "category": "supported",
    },

    # Customer support
    {
        "question": "How can I contact DemoBank customer support?",
        "expected_answer": "Contact support through the official app, which is available 24/7.",
        "expected_document_ids": ["DB-SUPPORT-001"],
        "category": "supported",
    },
    {
        "question": "Can I request a human customer support agent?",
        "expected_answer": "Yes, you can request a human agent during an automated support interaction.",
        "expected_document_ids": ["DB-SUPPORT-001"],
        "category": "supported",
    },
    {
        "question": "How do I file a complaint with DemoBank?",
        "expected_answer": "Submit a complaint through official support and retain the unique reference number.",
        "expected_document_ids": ["DB-SUPPORT-001"],
        "category": "supported",
    },

    # Digital banking
    {
        "question": "I cannot log in to my banking app. What should I do?",
        "expected_answer": "Check your credentials, reset your password through the app, and contact support if the issue persists.",
        "expected_document_ids": ["DB-DIGITAL-001", "DB-SEC-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if I lose the phone registered to my account?",
        "expected_answer": "Contact support and complete identity verification to recover account access.",
        "expected_document_ids": ["DB-DIGITAL-001", "DB-SEC-001"],
        "category": "supported",
    },
    
    # Fees and charges
    {
        "question": "Does DemoBank charge an annual debit card maintenance fee?",
        "expected_answer": "DemoBank does not charge an annual debit card maintenance fee.",
        "expected_document_ids": ["DB-FEES-001"],
        "category": "supported",
    },
    {
        "question": "Are withdrawals from other banks' ATMs free?",
        "expected_answer": "Other bank ATM operators may charge fees, which are shown before confirmation.",
        "expected_document_ids": ["DB-FEES-001", "DB-ATM-001"],
        "category": "supported",
    },

    # Loans
    {
        "question": "How can I apply for a personal loan?",
        "expected_answer": "Apply through the app with accurate personal and financial information.",
        "expected_document_ids": ["DB-LOAN-001"],
        "category": "supported",
    },
    {
        "question": "How long does personal loan application review take?",
        "expected_answer": "Complete applications aim to be reviewed within 5 business days.",
        "expected_document_ids": ["DB-LOAN-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if my loan repayment isn't reflected?",
        "expected_answer": "Check transaction history and contact support if the repayment is still missing after 2 business days.",
        "expected_document_ids": ["DB-LOAN-001"],
        "category": "supported",
    },

    # Money transfers
    {
        "question": "How long do external bank transfers take?",
        "expected_answer": "External bank transfers can take up to 2 business days.",
        "expected_document_ids": ["DB-TRANSFER-001"],
        "category": "supported",
    },
    {
        "question": "Can I cancel a bank transfer after completing it?",
        "expected_answer": "Completed transfers cannot be cancelled.",
        "expected_document_ids": ["DB-TRANSFER-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if I transfer money to the wrong recipient?",
        "expected_answer": "Contact support immediately; recovery is not guaranteed after the transfer is completed.",
        "expected_document_ids": ["DB-TRANSFER-001"],
        "category": "supported",
    },

    # Privacy and data protection
    {
        "question": "How does DemoBank protect customer information?",
        "expected_answer": "Customer information is used only for legitimate banking and support purposes with appropriate access controls.",
        "expected_document_ids": ["DB-PRIVACY-001"],
        "category": "supported",
    },
    {
        "question": "Can customer information be shared with third parties?",
        "expected_answer": "Information may be shared only with approved parties for authorized purposes.",
        "expected_document_ids": ["DB-PRIVACY-001"],
        "category": "supported",
    },
    {
        "question": "What happens if customer data is exposed?",
        "expected_answer": "Suspected data breaches must be reported immediately through internal security escalation.",
        "expected_document_ids": ["DB-PRIVACY-001"],
        "category": "supported",
    },

    # Refunds and reversals
    {
        "question": "How long does a failed transaction reversal take?",
        "expected_answer": "A failed transaction reversal may take up to 5 business days.",
        "expected_document_ids": ["DB-REFUND-001", "DB-TRANSFER-001"],
        "category": "supported",
    },
    {
        "question": "How long does a card payment refund take?",
        "expected_answer": "After the merchant initiates the refund, it may take up to 7 business days.",
        "expected_document_ids": ["DB-REFUND-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if I was charged twice?",
        "expected_answer": "Report the duplicate charge to support for investigation; confirmed duplicate charges are reversed.",
        "expected_document_ids": ["DB-REFUND-001", "DB-CARD-003"],
        "category": "supported",
    },

    # Transaction limits
    {
        "question": "What is the daily external bank transfer limit?",
        "expected_answer": "The daily external bank transfer limit is ₹1,00,000.",
        "expected_document_ids": ["DB-LIMITS-001"],
        "category": "supported",
    },
    {
        "question": "What is the maximum amount I can transfer internally in one transaction?",
        "expected_answer": "The maximum internal transfer per transaction is ₹1,00,000.",
        "expected_document_ids": ["DB-LIMITS-001"],
        "category": "supported",
    },
    # Cross-policy questions
    {
        "question": "How do I report an unauthorized transaction?",
        "expected_answer": "Report the unauthorized transaction to customer support immediately.",
        "expected_document_ids": ["DB-CARD-003", "DB-CARD-002", "DB-SEC-001"],
        "category": "supported",
    },
    {
        "question": "What should I do if my card is stolen and someone makes purchases?",
        "expected_answer": "Immediately report and block the card, and report the unrecognized transactions to support.",
        "expected_document_ids": ["DB-CARD-002", "DB-CARD-003"],
        "category": "supported",
    },
    {
        "question": "What should I do if an external transfer fails and money is deducted?",
        "expected_answer": "Check transaction history; the amount is generally returned, with reversal taking up to 5 business days.",
        "expected_document_ids": ["DB-TRANSFER-001", "DB-REFUND-001"],
        "category": "supported",
    },

    # Unsupported questions
    {
        "question": "Does DemoBank offer cryptocurrency trading?",
        "expected_answer": "The available policies do not specify cryptocurrency trading.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Can I earn cashback on every debit card purchase?",
        "expected_answer": "The available policies do not specify a cashback programme.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Does DemoBank provide international airport lounge access?",
        "expected_answer": "The available policies do not specify airport lounge access.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "What is the exact interest rate on DemoBank savings accounts?",
        "expected_answer": "The available policies do not specify savings account interest rates.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Does DemoBank support buying and selling stocks?",
        "expected_answer": "The available policies do not specify stock trading.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Can I get a premium metal debit card?",
        "expected_answer": "The available policies do not specify premium metal debit cards.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Does DemoBank provide travel insurance?",
        "expected_answer": "The available policies do not specify travel insurance.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
    {
        "question": "Can I open a joint account with another person?",
        "expected_answer": "The available policies do not specify joint account availability.",
        "expected_document_ids": [],
        "category": "unsupported",
    },
]

from dateutil import parser as dateparser
from pydantic import BaseModel, Field, field_validator


class LineItem(BaseModel):
    name: str
    quantity: float
    unit: str = Field(description="kg, litre, piece, etc.")
    unit_price: float
    total: float


class Invoice(BaseModel):
    vendor: str
    invoice_number: str | None = Field(
        default=None,
        description="The invoice number, usually labelled 'Invoice No' or 'Bill No'.",
    )
    date: str = Field(description="The date exactly as printed on the invoice. Do not reformat it.")
    items: list[LineItem]
    grand_total: float | None = Field(
        default=None,
        description="The total printed on the invoice. null if there is no total line. Never calculate it.",
    )

    @field_validator("date")
    @classmethod
    def normalise_date(cls, value: str) -> str:
        try:
            # dayfirst=True because Indian invoices use DD/MM/YYYY
            return dateparser.parse(value, dayfirst=True).date().isoformat()
        except (ValueError, OverflowError):
            raise ValueError(f"Could not understand date: {value!r}")

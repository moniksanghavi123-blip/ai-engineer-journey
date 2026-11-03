from pydantic import BaseModel, Field


class LineItem(BaseModel):
    name: str
    quantity: float
    unit: str = Field(description="kg, litre, piece, etc.")
    unit_price: float
    total: float


class Invoice(BaseModel):
    vendor: str
    invoice_number: str | None = None
    date: str = Field(description="YYYY-MM-DD")
    items: list[LineItem]
    grand_total: float

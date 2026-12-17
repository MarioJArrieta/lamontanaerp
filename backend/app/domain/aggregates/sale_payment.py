import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import Date, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.aggregates.base import Base
from app.domain.aggregates.tenant import TenantScoped
from app.domain.enums import PaymentMethod


class SalePayment(TenantScoped, Base):
    """Cada cobro o abono registrado sobre una venta. Sale.paid_amount es el
    acumulado; esta tabla guarda cuanto entro en cada pago y que dia, para que
    "Cobros de hoy" muestre solo lo abonado hoy y no todo lo pagado."""

    __tablename__ = "sale_payments"

    sale_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("sales.id"), nullable=False, index=True
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    payment_method: Mapped[PaymentMethod] = mapped_column(nullable=False)
    payment_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)

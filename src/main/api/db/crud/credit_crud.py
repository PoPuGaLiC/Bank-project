from sqlalchemy.orm import Session
from src.main.api.db.models.credit_table import Credit


class CreditCrudDb:
    @staticmethod
    def get_credit_by_id(db: Session, credit_id: str) -> Credit | None:
        return db.query(Credit).filter_by(id=credit_id).first()

    @staticmethod
    def get_credit_by_account_id(db: Session, account_id: str) -> Credit | None:
        return db.query(Credit).filter_by(id=account_id).first()

    @staticmethod
    def delete_credit(db: Session, credit_id: str) -> None:
        credit = db.query(Credit).filter_by(id=credit_id).first()
        if credit:
            db.delete(credit)
            db.commit()

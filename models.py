from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Customers(Base):
    __tablename__ = 'customers'
    customer_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_information = Column(String, primary_key=False )
    personal_specifics = Column(String, primary_key=False )
    company_id = Column(Integer, primary_key=False )
    manager_system_user_id = Column(Integer, primary_key=False )


class Companies(Base):
    __tablename__ = 'companies'
    company_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    industry = Column(String, primary_key=False )


class Interactions(Base):
    __tablename__ = 'interactions'
    interaction_id = Column(Integer, primary_key=True, autoincrement=True )
    date_time = Column(String, primary_key=False )
    summary = Column(String, primary_key=False )
    customer_id = Column(Integer, primary_key=False )
    company_id = Column(Integer, primary_key=False )
    creator_system_user_id = Column(Integer, primary_key=False )


class Opportunities(Base):
    __tablename__ = 'opportunities'
    opportunity_id = Column(Integer, primary_key=True, autoincrement=True )
    value = Column(Float, primary_key=False )
    stage = Column(String, primary_key=False )
    expected_closing_date = Column(Date, primary_key=False )
    company_id = Column(Integer, primary_key=False )
    customer_id = Column(Integer, primary_key=False )
    manager_system_user_id = Column(Integer, primary_key=False )


class SystemUsers(Base):
    __tablename__ = 'system_users'
    system_user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )



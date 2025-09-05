from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None
    personal_specifics: Optional[str]=None
    company_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None
    personal_specifics: Optional[str]=None
    company_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    date_time: Optional[Any]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    creator_system_user_id: Optional[int]=None


class ReadInteractions(BaseModel):
    date_time: Optional[Any]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    creator_system_user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_closing_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    customer_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None


class ReadOpportunities(BaseModel):
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_closing_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    customer_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None
    class Config:
        from_attributes = True


class SystemUsers(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None


class ReadSystemUsers(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None
    personal_specifics: Optional[str]=None
    company_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    contact_information: Optional[str]=None
    personal_specifics: Optional[str]=None
    company_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    date_time: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    creator_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    date_time: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    creator_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_closing_date: Optional[Any]=None
    company_id: Optional[int]=None
    customer_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_closing_date: Optional[Any]=None
    company_id: Optional[int]=None
    customer_id: Optional[int]=None
    manager_system_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostSystemUsers(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemUsersSystemUserId(BaseModel):
    system_user_id: Optional[int]=None
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True


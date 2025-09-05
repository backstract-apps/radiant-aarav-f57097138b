from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    contact_information: str = raw_data.contact_information
    personal_specifics: str = raw_data.personal_specifics
    company_id: int = raw_data.company_id
    manager_system_user_id: int = raw_data.manager_system_user_id

    record_to_be_added = {
        "name": name,
        "company_id": company_id,
        "personal_specifics": personal_specifics,
        "contact_information": contact_information,
        "manager_system_user_id": manager_system_user_id,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    contact_information: str = raw_data.contact_information
    personal_specifics: str = raw_data.personal_specifics
    company_id: int = raw_data.company_id
    manager_system_user_id: int = raw_data.manager_system_user_id

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "company_id": company_id,
            "customer_id": customer_id,
            "personal_specifics": personal_specifics,
            "contact_information": contact_information,
            "manager_system_user_id": manager_system_user_id,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def delete_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def get_opportunities(db: Session):

    query = db.query(models.Opportunities)

    opportunities_all = query.all()
    opportunities_all = (
        [new_data.to_dict() for new_data in opportunities_all]
        if opportunities_all
        else opportunities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_all": opportunities_all},
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    record_to_be_added = {"name": name, "address": address, "industry": industry}
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "industry": industry,
            "company_id": company_id,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def get_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    date_time: str = raw_data.date_time
    summary: str = raw_data.summary
    customer_id: int = raw_data.customer_id
    company_id: int = raw_data.company_id
    creator_system_user_id: int = raw_data.creator_system_user_id

    record_to_be_added = {
        "summary": summary,
        "date_time": date_time,
        "company_id": company_id,
        "customer_id": customer_id,
        "creator_system_user_id": creator_system_user_id,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def put_interactions_interaction_id(
    db: Session, raw_data: schemas.PutInteractionsInteractionId
):
    interaction_id: int = raw_data.interaction_id
    date_time: str = raw_data.date_time
    summary: str = raw_data.summary
    customer_id: int = raw_data.customer_id
    company_id: int = raw_data.company_id
    creator_system_user_id: int = raw_data.creator_system_user_id

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "summary": summary,
            "date_time": date_time,
            "company_id": company_id,
            "customer_id": customer_id,
            "interaction_id": interaction_id,
            "creator_system_user_id": creator_system_user_id,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def delete_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def get_system_users(db: Session):

    query = db.query(models.SystemUsers)

    system_users_all = query.all()
    system_users_all = (
        [new_data.to_dict() for new_data in system_users_all]
        if system_users_all
        else system_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_users_all": system_users_all},
    }
    return res


async def post_opportunities(db: Session, raw_data: schemas.PostOpportunities):
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_closing_date: datetime.date = raw_data.expected_closing_date
    company_id: int = raw_data.company_id
    customer_id: int = raw_data.customer_id
    manager_system_user_id: int = raw_data.manager_system_user_id

    record_to_be_added = {
        "stage": stage,
        "value": value,
        "company_id": company_id,
        "customer_id": customer_id,
        "expected_closing_date": expected_closing_date,
        "manager_system_user_id": manager_system_user_id,
    }
    new_opportunities = models.Opportunities(**record_to_be_added)
    db.add(new_opportunities)
    db.commit()
    db.refresh(new_opportunities)
    opportunities_inserted_record = new_opportunities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_inserted_record": opportunities_inserted_record},
    }
    return res


async def put_opportunities_opportunity_id(
    db: Session, raw_data: schemas.PutOpportunitiesOpportunityId
):
    opportunity_id: int = raw_data.opportunity_id
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_closing_date: datetime.date = raw_data.expected_closing_date
    company_id: int = raw_data.company_id
    customer_id: int = raw_data.customer_id
    manager_system_user_id: int = raw_data.manager_system_user_id

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))
    opportunities_edited_record = query.first()

    if opportunities_edited_record:
        for key, value in {
            "stage": stage,
            "value": value,
            "company_id": company_id,
            "customer_id": customer_id,
            "opportunity_id": opportunity_id,
            "expected_closing_date": expected_closing_date,
            "manager_system_user_id": manager_system_user_id,
        }.items():
            setattr(opportunities_edited_record, key, value)

        db.commit()
        db.refresh(opportunities_edited_record)

        opportunities_edited_record = (
            opportunities_edited_record.to_dict()
            if hasattr(opportunities_edited_record, "to_dict")
            else vars(opportunities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_edited_record": opportunities_edited_record},
    }
    return res


async def get_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    opportunities_one = query.first()

    opportunities_one = (
        (
            opportunities_one.to_dict()
            if hasattr(opportunities_one, "to_dict")
            else vars(opportunities_one)
        )
        if opportunities_one
        else opportunities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_one": opportunities_one},
    }
    return res


async def delete_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunities_deleted = record_to_delete.to_dict()
    else:
        opportunities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_deleted": opportunities_deleted},
    }
    return res


async def post_system_users(db: Session, raw_data: schemas.PostSystemUsers):
    name: str = raw_data.name
    role: str = raw_data.role

    record_to_be_added = {"name": name, "role": role}
    new_system_users = models.SystemUsers(**record_to_be_added)
    db.add(new_system_users)
    db.commit()
    db.refresh(new_system_users)
    system_users_inserted_record = new_system_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_users_inserted_record": system_users_inserted_record},
    }
    return res


async def put_system_users_system_user_id(
    db: Session, raw_data: schemas.PutSystemUsersSystemUserId
):
    system_user_id: int = raw_data.system_user_id
    name: str = raw_data.name
    role: str = raw_data.role

    query = db.query(models.SystemUsers)
    query = query.filter(and_(models.SystemUsers.system_user_id == system_user_id))
    system_users_edited_record = query.first()

    if system_users_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "system_user_id": system_user_id,
        }.items():
            setattr(system_users_edited_record, key, value)

        db.commit()
        db.refresh(system_users_edited_record)

        system_users_edited_record = (
            system_users_edited_record.to_dict()
            if hasattr(system_users_edited_record, "to_dict")
            else vars(system_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_users_edited_record": system_users_edited_record},
    }
    return res


async def delete_system_users_system_user_id(db: Session, system_user_id: int):

    query = db.query(models.SystemUsers)
    query = query.filter(and_(models.SystemUsers.system_user_id == system_user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        system_users_deleted = record_to_delete.to_dict()
    else:
        system_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_users_deleted": system_users_deleted},
    }
    return res


async def get_system_users_system_user_id(db: Session, system_user_id: int):

    query = db.query(models.SystemUsers)
    query = query.filter(and_(models.SystemUsers.system_user_id == system_user_id))

    system_users_one = query.first()

    system_users_one = (
        (
            system_users_one.to_dict()
            if hasattr(system_users_one, "to_dict")
            else vars(system_users_one)
        )
        if system_users_one
        else system_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_users_one": system_users_one},
    }
    return res

from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_id: Optional[int]=None


class ReadCustomers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    date: Optional[Any]=None
    type: Optional[str]=None
    summary: Optional[str]=None


class ReadInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    date: Optional[Any]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    responsible_employee_id: Optional[int]=None
    stage: Optional[str]=None
    value: Optional[float]=None
    description: Optional[str]=None


class ReadOpportunities(BaseModel):
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    responsible_employee_id: Optional[int]=None
    stage: Optional[str]=None
    value: Optional[float]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None


class ReadEmployees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    class Config:
        from_attributes = True




class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    date: Optional[str]=None
    type: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    date: Optional[str]=None
    type: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    responsible_employee_id: Optional[int]=None
    stage: Optional[str]=None
    value: Optional[Any]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    responsible_employee_id: Optional[int]=None
    stage: Optional[str]=None
    value: Optional[Any]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True


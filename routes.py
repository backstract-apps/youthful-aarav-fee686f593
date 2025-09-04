from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.put('/customers/customer_id/')
async def put_customers_customer_id(raw_data: schemas.PutCustomersCustomerId, db: Session = Depends(get_db)):
    try:
        return await service.put_customers_customer_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(raw_data: schemas.PostCustomers, db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/customer_id/')
async def delete_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/opportunity_id/')
async def get_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/opportunities/opportunity_id/')
async def delete_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(raw_data: schemas.PostEmployees, db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/customer_id/')
async def get_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/companies/')
async def post_companies(raw_data: schemas.PostCompanies, db: Session = Depends(get_db)):
    try:
        return await service.post_companies(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/companies/company_id/')
async def delete_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/')
async def get_opportunities(db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/')
async def get_companies(db: Session = Depends(get_db)):
    try:
        return await service.get_companies(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/companies/company_id/')
async def put_companies_company_id(raw_data: schemas.PutCompaniesCompanyId, db: Session = Depends(get_db)):
    try:
        return await service.put_companies_company_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/employee_id/')
async def get_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/company_id/')
async def get_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/interaction_id/')
async def get_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/interaction_id/')
async def put_interactions_interaction_id(raw_data: schemas.PutInteractionsInteractionId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_interaction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/interaction_id/')
async def delete_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/opportunities/')
async def post_opportunities(raw_data: schemas.PostOpportunities, db: Session = Depends(get_db)):
    try:
        return await service.post_opportunities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/opportunities/opportunity_id/')
async def put_opportunities_opportunity_id(raw_data: schemas.PutOpportunitiesOpportunityId, db: Session = Depends(get_db)):
    try:
        return await service.put_opportunities_opportunity_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/employee_id/')
async def delete_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/employee_id/')
async def put_employees_employee_id(raw_data: schemas.PutEmployeesEmployeeId, db: Session = Depends(get_db)):
    try:
        return await service.put_employees_employee_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))


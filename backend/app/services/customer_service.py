from sqlalchemy.orm import Session
from fastapi import HTTPException
from backend.app.repositories.customer_repository import CustomerRepository
from backend.app.schemas.customer import CustomerListResponse, CustomerDetailsResponse, CustomerSummarySchema

class CustomerService:

    @staticmethod
    def get_customers(db: Session, search: str = None, sort: str = None, page: int = 1, limit: int = 20) -> CustomerListResponse:
        skip = (page - 1) * limit
        total, customers = CustomerRepository.get_customers_paginated(db, search, sort, skip, limit)
        
        data = []
        for c in customers:
            data.append(CustomerSummarySchema(
                customer=c,
                prediction=c.prediction
            ))
            
        return CustomerListResponse(
            total=total,
            page=page,
            limit=limit,
            data=data
        )

    @staticmethod
    def get_customer_details(db: Session, customer_id: int) -> CustomerDetailsResponse:
        customer = CustomerRepository.get_customer_details(db, customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")
            
        return CustomerDetailsResponse(
            customer=customer,
            prediction=customer.prediction,
            activities=customer.activities
        )

    @staticmethod
    def get_opportunities(db: Session, opp_type: str):
        valid_types = ["high-value", "dormant", "churn", "cross-sell"]
        if opp_type not in valid_types:
            raise HTTPException(status_code=400, detail=f"Invalid opportunity type. Must be one of {valid_types}")
            
        customers = CustomerRepository.get_opportunities(db, opp_type)
        data = []
        for c in customers:
            data.append(CustomerSummarySchema(
                customer=c,
                prediction=c.prediction
            ))
        return data

from pydantic import BaseModel,field_validator,model_validator,computed_field

class Subscription(BaseModel):
    plan: str
    monthly_price: int
    months: int
    discount: int

    @field_validator('plan')
    @classmethod
    def plan_check(cls,value):
        if value.lower() not in ["basic" or "pro" or "enterprise"]:
            raise ValueError("Enter a proper plan")
        return value

    @field_validator('months')
    @classmethod
    def months_Check(ls,value):
        if value<0 or value>36:
            raise ValueError("Months need to be between 1 and 36 months")
        return value

    @field_validator('discount')
    @classmethod
    def discount_check(cls,value):
        if value<0 or value>50:
            raise ValueError("Discount can't be less than 0 percent or more than 50 percent")
        return value

    @model_validator(mode="after")
    @classmethod
    def basic_check(cls,value):
        if value.plan.lower()=="basic" and value.monthly_price>500:
            raise ValueError("For Basic, monthly price cannot be more than 500")
        return value

    @model_validator(mode="after")
    @classmethod
    def basic_check(cls,value):
        if value.plan.lower()=="pro" and value.monthly_price>2000:
            raise ValueError("For Pro, monthly price cannot be more than 500")
        return value

    @model_validator(mode="after")
    @classmethod
    def basic_check(cls,value):
        if value.plan.lower()=="enterprise" and value.monthly_price>10000:
            raise ValueError("For Enterprise, monthly price cannot be more than 500")
        return value

    @computed_field
    @property
    def price(self) -> int:
        return (self.monthly_price-self.discount/100*self.monthly_price)*self.months

plan=str(input("Enter a plan: "))
monthly_price=int(input("Enter the monthly price: "))
months=int(input("Enter the month: "))
discount=int(input("Enter the discount: "))
user=Subscription(plan=plan,monthly_price=monthly_price,months=months,discount=discount)
print(user.price)
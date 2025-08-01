from enum import Enum

class UserRole(str, Enum):
    customer = "customer"
    vendor = "vendor"
    driver = "driver"
    admin = "admin"  # for future use

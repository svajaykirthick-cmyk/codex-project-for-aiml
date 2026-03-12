from enum import StrEnum


class Role(StrEnum):
    TENANT = "TENANT"
    LANDLORD = "LANDLORD"
    ADMIN = "ADMIN"


class HouseType(StrEnum):
    BHK2 = "2BHK"
    BHK3 = "3BHK"
    BHK4 = "4BHK"


class PropertyStatus(StrEnum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    REMOVED = "REMOVED"


class VerificationStatus(StrEnum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"

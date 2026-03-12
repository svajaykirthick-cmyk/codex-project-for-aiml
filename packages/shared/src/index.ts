export * from "./openapi-types";

export type UserRole = "TENANT" | "LANDLORD" | "ADMIN";

export interface PropertyCardDTO {
  id: string;
  address: string;
  pincode: string;
  rent: number;
  houseType: "2BHK" | "3BHK" | "4BHK";
  bedrooms: number;
  verified: boolean;
  imageUrl?: string;
}

export interface TenantProfileDTO {
  name: string;
  occupation: string;
  company: string;
  transferLocation?: string;
  preferredLocation: string;
  expectedRent: number;
  familyMembers: number;
  preferredHouseType: "2BHK" | "3BHK" | "4BHK";
}

export interface AuthTokensDTO {
  accessToken: string;
  refreshToken: string;
  role: UserRole;
}

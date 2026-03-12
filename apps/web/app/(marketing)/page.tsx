import Link from "next/link";
import { PropertyCard } from "@/components/PropertyCard";
import { FilterPanel } from "@/components/FilterPanel";

const sampleProperties = [
  {
    id: "1",
    address: "HSR Layout, Bengaluru",
    pincode: "560102",
    rent: 35000,
    houseType: "3BHK" as const,
    bedrooms: 3,
    verified: true,
    imageUrl: "https://images.unsplash.com/photo-1564013799919-ab600027ffc6"
  },
  {
    id: "2",
    address: "Gachibowli, Hyderabad",
    pincode: "500032",
    rent: 28000,
    houseType: "2BHK" as const,
    bedrooms: 2,
    verified: true,
    imageUrl: "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c"
  }
];

export default function HomePage() {
  return (
    <main className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      <header className="mb-6 flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-2xl font-bold">House Rental Verification Platform</h1>
        <nav className="flex gap-3 text-sm">
          <Link href="/login" className="rounded bg-brand-500 px-4 py-2 text-white">Login</Link>
          <Link href="/tenant" className="rounded border px-4 py-2">Tenant</Link>
          <Link href="/landlord" className="rounded border px-4 py-2">Landlord</Link>
          <Link href="/admin" className="rounded border px-4 py-2">Admin</Link>
        </nav>
      </header>
      <FilterPanel />
      <section className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {sampleProperties.map((property) => (
          <PropertyCard key={property.id} property={property} />
        ))}
      </section>
    </main>
  );
}

import Link from "next/link";
import type { PropertyCardDTO } from "@house-rental/shared";

export function PropertyCard({ property }: { property: PropertyCardDTO }) {
  return (
    <article className="overflow-hidden rounded-xl border bg-white shadow-sm dark:bg-slate-900">
      <img src={property.imageUrl} alt={property.address} className="h-40 w-full object-cover" />
      <div className="space-y-2 p-4">
        <div className="flex items-center justify-between">
          <p className="font-semibold">INR {property.rent.toLocaleString()}</p>
          {property.verified ? <span className="rounded-full bg-emerald-100 px-2 py-1 text-xs">Verified</span> : null}
        </div>
        <p className="text-sm text-slate-600 dark:text-slate-300">{property.address}</p>
        <p className="text-sm">{property.bedrooms} bedrooms - {property.houseType}</p>
        <Link href={`/properties/${property.id}`} className="inline-block rounded bg-brand-500 px-3 py-2 text-sm text-white">
          View Details
        </Link>
      </div>
    </article>
  );
}

import { UploadDropzone } from "@/components/UploadDropzone";
import { StatusBadge } from "@/components/StatusBadge";

export default function LandlordDashboardPage() {
  return (
    <main className="mx-auto max-w-6xl px-4 py-8">
      <h1 className="mb-4 text-2xl font-semibold">Landlord Dashboard</h1>
      <StatusBadge label="PAN verification required" tone="warning" />
      <section className="mt-4 grid gap-4 md:grid-cols-2">
        <div className="rounded-xl border bg-white p-4 dark:bg-slate-900">
          <h2 className="mb-3 font-medium">Create Property Listing</h2>
          <div className="grid gap-2">
            <input className="rounded border px-3 py-2" placeholder="Address" />
            <input className="rounded border px-3 py-2" placeholder="PIN code" />
            <input className="rounded border px-3 py-2" placeholder="Rent" />
            <textarea className="rounded border px-3 py-2" placeholder="Description" />
          </div>
        </div>
        <div className="rounded-xl border bg-white p-4 dark:bg-slate-900">
          <h2 className="mb-3 font-medium">Upload media</h2>
          <UploadDropzone />
        </div>
      </section>
    </main>
  );
}

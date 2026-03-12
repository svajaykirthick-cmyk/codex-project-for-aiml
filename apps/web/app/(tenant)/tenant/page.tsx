import { UploadDropzone } from "@/components/UploadDropzone";
import { StatusBadge } from "@/components/StatusBadge";

export default function TenantDashboardPage() {
  return (
    <main className="mx-auto max-w-6xl px-4 py-8">
      <h1 className="mb-4 text-2xl font-semibold">Tenant Dashboard</h1>
      <StatusBadge label="Verified tenant flow enabled" tone="success" />
      <section className="mt-4 grid gap-4 md:grid-cols-2">
        <div className="rounded-xl border bg-white p-4 dark:bg-slate-900">
          <h2 className="mb-3 font-medium">Tenant Profile</h2>
          <div className="grid gap-2">
            <input className="rounded border px-3 py-2" placeholder="Occupation" />
            <input className="rounded border px-3 py-2" placeholder="Company" />
            <input className="rounded border px-3 py-2" placeholder="Preferred location" />
            <input className="rounded border px-3 py-2" placeholder="Expected rent" />
          </div>
        </div>
        <div className="rounded-xl border bg-white p-4 dark:bg-slate-900">
          <h2 className="mb-3 font-medium">Upload ID Document</h2>
          <UploadDropzone />
        </div>
      </section>
    </main>
  );
}

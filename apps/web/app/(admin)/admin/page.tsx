import { DataTable } from "@/components/DataTable";

export default function AdminDashboardPage() {
  return (
    <main className="mx-auto max-w-7xl px-4 py-8">
      <h1 className="mb-4 text-2xl font-semibold">Admin Dashboard</h1>
      <DataTable
        title="Users"
        columns={["Name", "Phone", "Role", "Status"]}
        rows={[
          ["Ravi Kumar", "+919999999999", "Landlord", "Active"],
          ["Anita Singh", "+918888888888", "Tenant", "Active"]
        ]}
      />
    </main>
  );
}

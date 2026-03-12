export function FilterPanel() {
  return (
    <section className="rounded-xl border bg-white p-4 shadow-sm dark:bg-slate-900">
      <h2 className="mb-3 font-medium">Smart Filters</h2>
      <div className="grid gap-3 md:grid-cols-4">
        <input className="rounded border px-3 py-2" placeholder="Location" />
        <input className="rounded border px-3 py-2" placeholder="Rent Range" />
        <select className="rounded border px-3 py-2"><option>House Type</option><option>2BHK</option><option>3BHK</option><option>4BHK</option></select>
        <input className="rounded border px-3 py-2" placeholder="Family Size" />
      </div>
    </section>
  );
}

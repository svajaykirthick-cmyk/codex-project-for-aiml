interface DataTableProps {
  title: string;
  columns: string[];
  rows: string[][];
}

export function DataTable({ title, columns, rows }: DataTableProps) {
  return (
    <section className="rounded-xl border bg-white p-4 dark:bg-slate-900">
      <h2 className="mb-3 font-medium">{title}</h2>
      <div className="overflow-x-auto">
        <table className="w-full border-collapse text-left text-sm">
          <thead>
            <tr>
              {columns.map((col) => (
                <th key={col} className="border-b px-2 py-2">{col}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, idx) => (
              <tr key={idx}>
                {row.map((cell, cid) => (
                  <td key={`${idx}-${cid}`} className="border-b px-2 py-2">{cell}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

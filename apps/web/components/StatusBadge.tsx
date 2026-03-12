export function StatusBadge({ label, tone }: { label: string; tone: "success" | "warning" | "neutral" }) {
  const className =
    tone === "success"
      ? "bg-emerald-100 text-emerald-800"
      : tone === "warning"
        ? "bg-amber-100 text-amber-800"
        : "bg-slate-100 text-slate-800";

  return <span className={`inline-flex rounded-full px-3 py-1 text-sm ${className}`}>{label}</span>;
}

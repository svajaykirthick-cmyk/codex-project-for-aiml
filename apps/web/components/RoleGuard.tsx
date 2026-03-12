import type { ReactNode } from "react";

export function RoleGuard({ role, expected, children }: { role: string; expected: string; children: ReactNode }) {
  if (role !== expected) {
    return <p className="rounded border bg-amber-50 p-3 text-sm">Access denied for current role.</p>;
  }

  return <>{children}</>;
}

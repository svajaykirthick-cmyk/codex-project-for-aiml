import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "House Rental Verification Platform",
  description: "Secure platform connecting verified landlords and tenants."
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen bg-gradient-to-b from-slate-100 to-white dark:from-slate-900 dark:to-slate-950">
          {children}
        </div>
      </body>
    </html>
  );
}

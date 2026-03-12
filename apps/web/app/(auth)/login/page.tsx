"use client";

import { useState } from "react";

export default function LoginPage() {
  const [phone, setPhone] = useState("");
  const [otp, setOtp] = useState("");
  const [requested, setRequested] = useState(false);

  return (
    <main className="mx-auto max-w-md px-4 py-16">
      <h1 className="mb-6 text-2xl font-semibold">Phone OTP Login</h1>
      <div className="space-y-4 rounded-xl border bg-white p-6 shadow-sm dark:bg-slate-900">
        <input
          className="w-full rounded border px-3 py-2"
          placeholder="Phone number"
          value={phone}
          onChange={(e) => setPhone(e.target.value)}
        />
        {!requested ? (
          <button className="w-full rounded bg-brand-500 px-3 py-2 text-white" onClick={() => setRequested(true)}>
            Request OTP
          </button>
        ) : (
          <>
            <input
              className="w-full rounded border px-3 py-2"
              placeholder="Enter OTP"
              value={otp}
              onChange={(e) => setOtp(e.target.value)}
            />
            <button className="w-full rounded bg-brand-700 px-3 py-2 text-white">Verify & Login</button>
          </>
        )}
      </div>
    </main>
  );
}

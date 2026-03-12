"use client";

import { useState } from "react";

export function UploadDropzone() {
  const [fileName, setFileName] = useState<string>("");

  return (
    <label className="block cursor-pointer rounded border border-dashed p-6 text-center">
      <input
        type="file"
        className="hidden"
        onChange={(e) => setFileName(e.target.files?.[0]?.name ?? "")}
      />
      <p className="text-sm text-slate-500">Click to select secure upload file</p>
      {fileName ? <p className="mt-2 text-sm font-medium">{fileName}</p> : null}
    </label>
  );
}

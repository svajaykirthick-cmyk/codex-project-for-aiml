import { ChatbotWidget } from "@/components/ChatbotWidget";

export default function PropertyDetailPage({ params }: { params: { id: string } }) {
  return (
    <main className="mx-auto max-w-4xl px-4 py-8">
      <h1 className="text-2xl font-semibold">Property #{params.id}</h1>
      <p className="mt-2 text-slate-600 dark:text-slate-300">
        Verified property details, landlord verification status, amenities, and secure contact flow.
      </p>
      <ChatbotWidget />
    </main>
  );
}

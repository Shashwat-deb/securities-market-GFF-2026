export default function InterpretationInbox() {
  return (
    <div className="p-8 h-full flex flex-col">
      <h2 className="text-2xl font-semibold text-slate-800 mb-6">Interpretation Inbox</h2>
      <div className="flex-1 bg-white rounded-lg shadow-sm border border-slate-200 p-6">
        <p className="text-slate-600">Pending obligations awaiting verification.</p>
      </div>
    </div>
  );
}

export default function Ingest() {
  return (
    <div className="p-8">
      <h2 className="text-2xl font-semibold text-slate-800 mb-6">Ingest Regulatory Circular</h2>
      <div className="bg-white p-6 rounded-lg shadow-sm border border-slate-200">
        <p className="text-slate-600 mb-4">Upload a PDF or plain text circular for AI analysis.</p>
        <div className="border-2 border-dashed border-slate-300 rounded-lg p-12 text-center bg-slate-50">
          <p className="text-slate-500">Drag and drop file here, or click to browse</p>
        </div>
      </div>
    </div>
  );
}

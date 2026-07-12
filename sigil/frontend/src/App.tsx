import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { Shield, FileText, CheckSquare, PlayCircle, PenTool, Activity, Globe } from 'lucide-react';
import Ingest from './pages/Ingest';
import InterpretationInbox from './pages/InterpretationInbox';
import Sandbox from './pages/Sandbox';
import Sign from './pages/Sign';
import AuditLog from './pages/AuditLog';
import InclusivityPreview from './pages/InclusivityPreview';

function App() {
  return (
    <Router>
      <div className="flex h-screen bg-slate-50 font-sans">
        {/* Sidebar */}
        <div className="w-64 bg-slate-900 text-slate-300 flex flex-col">
          <div className="p-4 flex items-center gap-3 border-b border-slate-800 mb-4">
            <Shield className="w-8 h-8 text-slate-100" />
            <h1 className="text-xl font-bold text-slate-100">Sigil</h1>
          </div>
          <nav className="flex-1">
            <Link to="/" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <FileText className="w-5 h-5" /> Ingest
            </Link>
            <Link to="/verify" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <CheckSquare className="w-5 h-5" /> Verify Inbox
            </Link>
            <Link to="/sandbox" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <PlayCircle className="w-5 h-5" /> Sandbox
            </Link>
            <Link to="/sign" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <PenTool className="w-5 h-5" /> Sign & Deploy
            </Link>
            <Link to="/audit" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <Activity className="w-5 h-5" /> Audit Log
            </Link>
            <Link to="/inclusivity" className="flex items-center gap-3 px-6 py-3 hover:bg-slate-800 hover:text-slate-100 transition-colors">
              <Globe className="w-5 h-5" /> Inclusivity
            </Link>
          </nav>
          <div className="p-4 border-t border-slate-800 text-sm text-slate-500">
            Compliance Officer A
          </div>
        </div>

        {/* Main Content */}
        <div className="flex-1 overflow-auto">
          <Routes>
            <Route path="/" element={<Ingest />} />
            <Route path="/verify" element={<InterpretationInbox />} />
            <Route path="/sandbox" element={<Sandbox />} />
            <Route path="/sign" element={<Sign />} />
            <Route path="/audit" element={<AuditLog />} />
            <Route path="/inclusivity" element={<InclusivityPreview />} />
          </Routes>
        </div>
      </div>
    </Router>
  );
}

export default App;

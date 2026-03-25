import { useState } from 'react';
import { api } from '@/services/api';

export function DockingForm() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');

  const submit = async () => {
    if (!file) {
      setMessage('Please choose a ligand .pdbqt file.');
      return;
    }
    setLoading(true);
    try {
      const form = new FormData();
      form.append('ligand', file);
      const { data } = await api.post('/dock', form);
      setMessage(`Docking job submitted. Job ID: ${data.job_id}`);
    } catch (err: any) {
      setMessage(err?.response?.data?.detail || 'Docking failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4 rounded-lg border border-slate-700 p-5">
      <input
        type="file"
        accept=".pdbqt"
        onChange={(e) => setFile(e.target.files?.[0] || null)}
        className="block w-full text-sm"
      />
      <button
        onClick={submit}
        disabled={loading}
        className="rounded bg-cyan-600 px-4 py-2 disabled:opacity-50"
      >
        {loading ? 'Running docking...' : 'Run Docking'}
      </button>
      {message && <p className="text-sm text-cyan-300">{message}</p>}
    </div>
  );
}

import { Layout } from '@/components/Layout';
import { InteractionTable } from '@/components/InteractionTable';
import { useInteractions } from '@/hooks/useInteractions';
import { useState } from 'react';

export default function SearchPage() {
  const [protein, setProtein] = useState('');
  const [interactionType, setInteractionType] = useState('');
  const [source, setSource] = useState('');
  const { data, isLoading } = useInteractions({ protein, interaction_type: interactionType, source, page: 1, page_size: 20 });

  return (
    <Layout>
      <h1 className="mb-4 text-xl font-semibold">HPI Search</h1>
      <div className="mb-6 grid gap-3 md:grid-cols-3">
        <input className="rounded bg-slate-900 p-2" placeholder="Protein" value={protein} onChange={(e) => setProtein(e.target.value)} />
        <input className="rounded bg-slate-900 p-2" placeholder="Interaction type" value={interactionType} onChange={(e) => setInteractionType(e.target.value)} />
        <input className="rounded bg-slate-900 p-2" placeholder="Source" value={source} onChange={(e) => setSource(e.target.value)} />
      </div>
      {isLoading ? <p>Loading interactions...</p> : <InteractionTable items={data?.items || []} />}
    </Layout>
  );
}

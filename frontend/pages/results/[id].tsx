import { Layout } from '@/components/Layout';
import { api } from '@/services/api';
import { useQuery } from '@tanstack/react-query';
import { useRouter } from 'next/router';

export default function ResultPage() {
  const router = useRouter();
  const { id } = router.query;

  const { data, isLoading } = useQuery({
    queryKey: ['results', id],
    enabled: !!id,
    queryFn: async () => {
      const { data } = await api.get(`/results/${id}`);
      return data;
    },
  });

  return (
    <Layout>
      <h1 className="mb-4 text-xl font-semibold">Docking Results</h1>
      {isLoading ? (
        <p>Loading docking results...</p>
      ) : (
        <div className="space-y-3">
          <p>
            Job #{data?.job?.id} - {data?.job?.status}
          </p>
          <div className="rounded-lg border border-slate-700 p-4">
            {(data?.results || []).map((row: any) => (
              <div key={row.mode} className="border-b border-slate-800 py-2 last:border-0">
                Mode {row.mode}: affinity {row.affinity_kcal_mol} kcal/mol | RMSD(LB/UB) {row.rmsd_lb} / {row.rmsd_ub}
              </div>
            ))}
          </div>
        </div>
      )}
    </Layout>
  );
}

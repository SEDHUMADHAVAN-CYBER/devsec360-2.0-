import { Layout } from '@/components/Layout';

export default function HomePage() {
  return (
    <Layout>
      <h1 className="text-2xl font-semibold">Host–Pathogen Interaction & Docking Platform</h1>
      <p className="mt-3 max-w-3xl text-slate-300">
        Unified platform for SARS-CoV-2 host-pathogen interaction search, docking simulations against Spike protein,
        and binding visualization.
      </p>
    </Layout>
  );
}

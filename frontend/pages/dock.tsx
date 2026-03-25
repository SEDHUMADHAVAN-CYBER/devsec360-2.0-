import { DockingForm } from '@/components/DockingForm';
import { Layout } from '@/components/Layout';
import { ThreeDViewerPlaceholder } from '@/components/ThreeDViewerPlaceholder';

export default function DockPage() {
  return (
    <Layout>
      <h1 className="mb-4 text-xl font-semibold">Molecular Docking</h1>
      <div className="grid gap-6 md:grid-cols-2">
        <DockingForm />
        <ThreeDViewerPlaceholder />
      </div>
    </Layout>
  );
}

interface Interaction {
  id: number;
  virus_protein: string;
  host_protein: string;
  interaction_type: string;
  source: string;
}

export function InteractionTable({ items }: { items: Interaction[] }) {
  return (
    <div className="overflow-x-auto rounded-lg border border-slate-700">
      <table className="w-full text-sm">
        <thead className="bg-slate-900 text-left">
          <tr>
            <th className="p-3">Virus Protein</th>
            <th className="p-3">Host Protein</th>
            <th className="p-3">Interaction</th>
            <th className="p-3">Source</th>
          </tr>
        </thead>
        <tbody>
          {items.map((row) => (
            <tr key={row.id} className="border-t border-slate-800">
              <td className="p-3">{row.virus_protein}</td>
              <td className="p-3">{row.host_protein}</td>
              <td className="p-3">{row.interaction_type}</td>
              <td className="p-3">{row.source}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

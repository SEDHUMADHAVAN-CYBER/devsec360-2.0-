import { useQuery } from '@tanstack/react-query';
import { api } from '@/services/api';

export function useInteractions(params: Record<string, string | number>) {
  return useQuery({
    queryKey: ['interactions', params],
    queryFn: async () => {
      const { data } = await api.get('/interactions', { params });
      return data;
    },
  });
}

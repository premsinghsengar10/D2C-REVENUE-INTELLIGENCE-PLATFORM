import { useQuery } from "@tanstack/react-query";
import { fetchHealth } from "@/services/endpoints";

export function useHealthQuery() {
  return useQuery({
    queryKey: ["system", "health"],
    queryFn: fetchHealth,
    retry: 1,
    refetchOnWindowFocus: false,
  });
}

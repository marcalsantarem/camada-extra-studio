import catalog from "../../assets/models/catalog.json";

export interface CatalogModel {
  id: string;
  file: string;
  category: string;
  tags: string[];
  size: [number, number, number];
  minY: number;
  center: [number, number];
  animated: boolean;
  author: string;
  license: string;
}

const byId = new Map<string, CatalogModel>((catalog.models as unknown as CatalogModel[]).map((m) => [m.id, m]));
export const modelIds = [...byId.keys()];
export const hdriNames = catalog.hdri as string[];
export const getModel = (id: string): CatalogModel => {
  const m = byId.get(id);
  if (!m) throw new Error(`modelo "${id}" não está em assets/models/catalog.json`);
  return m;
};

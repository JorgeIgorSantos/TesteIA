'use client';

import React, { useEffect, useState } from 'react';
import { Package, Search, Plus, Filter } from 'lucide-react';
import api from '@/lib/api';

interface Part {
  id: number;
  name: string;
  sku: string;
  quantity: number;
  sale_price: number;
  average_cost: number;
  min_qty: number;
}

export default function PartsPage() {
  const [parts, setParts] = useState<Part[]>([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadParts() {
      try {
        const { data } = await api.get('/parts', {
          params: { search: search || undefined }
        });
        setParts(data);
      } catch (error) {
        console.error('Error loading parts', error);
      } finally {
        setLoading(false);
      }
    }
    const timeoutId = setTimeout(loadParts, 500);
    return () => clearTimeout(timeoutId);
  }, [search]);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Peças</h1>
          <p className="text-gray-500">Gerencie seu catálogo de peças automotivas.</p>
        </div>
        <button className="flex items-center rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700">
          <Plus size={18} className="mr-2" />
          Nova Peça
        </button>
      </div>

      <div className="flex gap-4 items-center">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" size={18} />
          <input
            type="text"
            placeholder="Buscar por nome, SKU, código..."
            className="w-full rounded-lg border border-gray-300 pl-10 pr-4 py-2 focus:border-blue-500 focus:outline-none"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
        <button className="flex items-center rounded-lg border border-gray-300 px-4 py-2 text-sm text-gray-600 hover:bg-gray-50">
          <Filter size={18} className="mr-2" />
          Filtros
        </button>
      </div>

      <div className="rounded-xl border border-gray-100 bg-white shadow-sm overflow-hidden">
        <table className="w-full text-left text-sm">
          <thead className="bg-gray-50 border-b">
            <tr>
              <th className="px-6 py-4 font-semibold">Peça</th>
              <th className="px-6 py-4 font-semibold">SKU</th>
              <th className="px-6 py-4 font-semibold">Estoque</th>
              <th className="px-6 py-4 font-semibold">Custo Médio</th>
              <th className="px-6 py-4 font-semibold">Preço Venda</th>
              <th className="px-6 py-4 font-semibold">Status</th>
              <th className="px-6 py-4"></th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {loading ? (
              <tr><td colSpan={7} className="px-6 py-4 text-center">Carregando...</td></tr>
            ) : parts.length === 0 ? (
              <tr><td colSpan={7} className="px-6 py-4 text-center">Nenhuma peça encontrada.</td></tr>
            ) : parts.map((part) => (
              <tr key={part.id} className="hover:bg-gray-50 transition-colors">
                <td className="px-6 py-4 font-medium text-gray-900">{part.name}</td>
                <td className="px-6 py-4 text-gray-600">{part.sku}</td>
                <td className="px-6 py-4">
                  <span className={clsx(
                    "font-bold",
                    part.quantity <= part.min_qty ? "text-red-600" : "text-gray-900"
                  )}>
                    {part.quantity}
                  </span>
                  {part.quantity <= part.min_qty && (
                    <span className="ml-2 text-[10px] bg-red-100 text-red-700 px-1.5 py-0.5 rounded font-bold uppercase">Baixo</span>
                  )}
                </td>
                <td className="px-6 py-4 text-gray-600">R$ {part.average_cost.toFixed(2)}</td>
                <td className="px-6 py-4 text-gray-600 font-bold">R$ {part.sale_price.toFixed(2)}</td>
                <td className="px-6 py-4">
                  <span className="inline-flex items-center rounded-full bg-green-100 px-2.5 py-0.5 text-xs font-medium text-green-800">
                    Ativo
                  </span>
                </td>
                <td className="px-6 py-4 text-right">
                  <button className="text-blue-600 hover:underline">Editar</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// Utility to merge classes
function clsx(...classes: string[]) {
  return classes.filter(Boolean).join(' ');
}

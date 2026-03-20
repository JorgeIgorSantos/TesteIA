'use client';

import React, { useEffect, useState } from 'react';
import { 
  Package, 
  TrendingUp, 
  AlertTriangle, 
  DollarSign, 
  ShoppingCart,
  Truck
} from 'lucide-react';
import api from '@/lib/api';

interface Stats {
  total_parts: number;
  total_stock_value: number;
  low_stock_count: number;
  total_sales_count: number;
  total_sales_value: number;
  total_profit: number;
}

export default function Dashboard() {
  const [stats, setStats] = useState<Stats | null>(null);

  useEffect(() => {
    async function loadStats() {
      try {
        const { data } = await api.get('/dashboard');
        setStats(data);
      } catch (error) {
        console.error('Error loading stats', error);
      }
    }
    loadStats();
  }, []);

  if (!stats) return <div>Carregando indicadores...</div>;

  const cards = [
    { title: 'Total de Peças', value: stats.total_parts, icon: Package, color: 'bg-blue-500' },
    { title: 'Valor do Estoque', value: `R$ ${stats.total_stock_value.toLocaleString()}`, icon: DollarSign, color: 'bg-green-500' },
    { title: 'Estoque Baixo', value: stats.low_stock_count, icon: AlertTriangle, color: 'bg-amber-500' },
    { title: 'Vendas Realizadas', value: stats.total_sales_count, icon: ShoppingCart, color: 'bg-purple-500' },
    { title: 'Faturamento', value: `R$ ${stats.total_sales_value.toLocaleString()}`, icon: TrendingUp, color: 'bg-emerald-500' },
    { title: 'Lucro Estimado', value: `R$ ${stats.total_profit.toLocaleString()}`, icon: TrendingUp, color: 'bg-indigo-500' },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-500">Bem-vindo ao sistema de gestão de estoque.</p>
      </div>

      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {cards.map((card) => {
          const Icon = card.icon;
          return (
            <div key={card.title} className="rounded-xl bg-white p-6 shadow-sm border border-gray-100 flex items-center">
              <div className={`${card.color} rounded-lg p-3 text-white mr-4`}>
                <Icon size={24} />
              </div>
              <div>
                <p className="text-sm font-medium text-gray-500">{card.title}</p>
                <p className="text-2xl font-bold text-gray-900">{card.value}</p>
              </div>
            </div>
          );
        })}
      </div>

      {/* Placeholder for charts and recent activities */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <div className="rounded-xl bg-white p-6 shadow-sm border border-gray-100 min-h-[300px]">
          <h3 className="text-lg font-bold mb-4">Vendas Recentes</h3>
          <p className="text-gray-400 text-sm">Nenhuma venda recente para exibir.</p>
        </div>
        <div className="rounded-xl bg-white p-6 shadow-sm border border-gray-100 min-h-[300px]">
          <h3 className="text-lg font-bold mb-4">Alertas de Estoque</h3>
          <p className="text-gray-400 text-sm">Tudo em dia com o estoque.</p>
        </div>
      </div>
    </div>
  );
}

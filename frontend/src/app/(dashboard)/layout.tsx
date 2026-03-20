'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  LayoutDashboard, 
  Package, 
  Truck, 
  ArrowRightLeft, 
  ShoppingCart, 
  Users, 
  LogOut,
  ChevronRight
} from 'lucide-react';
import { useAuth } from '@/context/AuthContext';
import { clsx } from 'clsx';

const menuItems = [
  { name: 'Dashboard', href: '/', icon: LayoutDashboard },
  { name: 'Peças', href: '/parts', icon: Package },
  { name: 'Fornecedores', href: '/suppliers', icon: Truck },
  { name: 'Estoque', href: '/stock', icon: ArrowRightLeft },
  { name: 'Vendas', href: '/sales', icon: ShoppingCart },
  { name: 'Usuários', href: '/users', icon: Users },
];

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const { user, logout, isLoading } = useAuth();

  if (isLoading) return <div className="flex h-screen items-center justify-center">Carregando...</div>;
  if (!user) return null; // Auth guard can be implemented in a middleware or here

  return (
    <div className="flex min-h-screen bg-gray-50">
      {/* Sidebar */}
      <aside className="fixed left-0 top-0 z-40 h-screen w-64 border-r bg-white transition-transform">
        <div className="flex h-full flex-col px-3 py-4">
          <div className="mb-10 px-4 py-2 text-xl font-bold text-blue-600 flex items-center gap-2">
            <Package size={28} />
            AutoStock
          </div>
          
          <nav className="flex-1 space-y-1 font-medium">
            {menuItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.href;
              return (
                <Link
                  key={item.name}
                  href={item.href}
                  className={clsx(
                    "flex items-center rounded-lg px-4 py-2.5 text-sm transition-colors",
                    isActive 
                      ? "bg-blue-50 text-blue-700" 
                      : "text-gray-600 hover:bg-gray-100 hover:text-gray-900"
                  )}
                >
                  <Icon className="mr-3" size={20} />
                  {item.name}
                </Link>
              );
            })}
          </nav>

          <div className="border-t pt-4">
            <div className="mb-4 px-4 py-2">
              <p className="text-sm font-semibold text-gray-900">{user.full_name}</p>
              <p className="text-xs text-gray-500 capitalize">{user.role}</p>
            </div>
            <button
              onClick={logout}
              className="flex w-full items-center rounded-lg px-4 py-2.5 text-sm text-red-600 hover:bg-red-50 transition-colors"
            >
              <LogOut className="mr-3" size={20} />
              Sair
            </button>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="ml-64 flex-1 p-8">
        {children}
      </main>
    </div>
  );
}

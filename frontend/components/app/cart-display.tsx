import { useRoomContext } from '@livekit/components-react';
import { RoomEvent } from 'livekit-client';
import { useEffect, useState } from 'react';

interface CartItem {
    name: string;
    quantity: number;
    price: number;
    subtotal: number;
}

interface CartState {
    items: CartItem[];
    total: number;
}

export function CartDisplay() {
    const room = useRoomContext();
    const [cart, setCart] = useState<CartState>({ items: [], total: 0 });

    useEffect(() => {
        const handleData = (payload: Uint8Array, participant: any, kind: any, topic?: string) => {
            if (topic === 'cart_update') {
                const str = new TextDecoder().decode(payload);
                try {
                    const data = JSON.parse(str);
                    if (data.type === 'cart_update') {
                        setCart({ items: data.items, total: data.total });
                    }
                } catch (e) {
                    console.error('Failed to parse cart update', e);
                }
            }
        };

        room.on(RoomEvent.DataReceived, handleData);
        return () => {
            room.off(RoomEvent.DataReceived, handleData);
        };
    }, [room]);

    if (cart.items.length === 0) return null;

    return (
        <div className="absolute top-20 right-4 z-50 w-72 rounded-xl bg-white/95 p-4 shadow-xl backdrop-blur-md dark:bg-zinc-900/95 border border-green-200 dark:border-green-900/50 transition-all duration-300 animate-in fade-in slide-in-from-right-5">
            <h3 className="mb-3 text-lg font-bold text-green-700 dark:text-green-400 flex items-center gap-2 border-b border-green-100 dark:border-green-900/50 pb-2">
                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="9" cy="21" r="1" /><circle cx="20" cy="21" r="1" /><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6" /></svg>
                Your Cart
            </h3>
            <div className="max-h-60 overflow-y-auto space-y-2 pr-1 custom-scrollbar">
                {cart.items.map((item, i) => (
                    <div key={i} className="flex justify-between items-center text-sm group">
                        <div className="flex items-center gap-2 text-gray-700 dark:text-gray-300">
                            <span className="bg-green-100 dark:bg-green-900/30 text-green-700 dark:text-green-400 px-1.5 py-0.5 rounded text-xs font-medium">
                                {item.quantity}x
                            </span>
                            <span className="truncate max-w-[120px]" title={item.name}>{item.name}</span>
                        </div>
                        <span className="font-medium text-gray-900 dark:text-white tabular-nums">
                            ${item.subtotal.toFixed(2)}
                        </span>
                    </div>
                ))}
            </div>
            <div className="mt-4 border-t border-gray-200 dark:border-gray-800 pt-3 flex justify-between items-center font-bold text-green-700 dark:text-green-400">
                <span>Total</span>
                <span className="text-lg">${cart.total.toFixed(2)}</span>
            </div>
        </div>
    );
}

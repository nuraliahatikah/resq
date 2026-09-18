import { BriefcaseMedical, Droplets, Layers, Package, Sailboat } from 'lucide-react'
import { useState } from 'react'
import { Button } from '../components/Button'
import { DataTable } from '../components/DataTable'
import { Modal } from '../components/Modal'
import { OrgBadge } from '../components/OrgBadge'
import { useApp } from '../context/AppContext'
import type { InventoryItem } from '../types'

const itemIcons: Record<string, typeof Package> = {
  'Food Packs': Package,
  Boats: Sailboat,
  Blankets: Layers,
  'Medical Kits': BriefcaseMedical,
  'Water Bottles': Droplets,
}

export default function Resources() {
  const { inventory, requestResources, resourceRequests } = useApp()
  const [open, setOpen] = useState(false)
  const [item, setItem] = useState(inventory[0]?.item ?? 'Food Packs')
  const [quantity, setQuantity] = useState(50)
  const [notes, setNotes] = useState('')
  const [error, setError] = useState('')

  function submit() {
    if (!item || quantity <= 0) {
      setError('Please choose an item and a valid quantity.')
      return
    }
    requestResources(item, quantity, notes)
    setOpen(false)
    setNotes('')
    setError('')
  }

  return (
    <div className="flex-1 px-5 py-6 lg:px-8">
      <OrgBadge />
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-[22px] font-semibold text-[#101936]">Resource Inventory</h1>
        <Button onClick={() => setOpen(true)}>Request More Resources</Button>
      </div>

      <div className="rounded-xl border border-gray-100 bg-white shadow-sm">
        <DataTable
          rows={inventory}
          rowKey={(row) => row.id}
          columns={[
            {
              key: 'item',
              header: 'Item',
              render: (row: InventoryItem) => {
                const Icon = itemIcons[row.item] ?? Package
                return (
                  <span className="flex items-center gap-2 font-medium">
                    <Icon className="h-4 w-4 text-[#1769E8]" />
                    {row.item}
                  </span>
                )
              },
            },
            { key: 'available', header: 'Available', render: (row) => row.available },
            { key: 'inUse', header: 'In Use', render: (row) => row.inUse },
            { key: 'reserved', header: 'Reserved', render: (row) => row.reserved },
            { key: 'total', header: 'Total', render: (row) => <span className="font-semibold">{row.total}</span> },
          ]}
        />
      </div>

      {resourceRequests.length > 0 ? (
        <p className="mt-3 text-[12px] text-[#64748B]">
          Latest request: {resourceRequests[0].quantity} {resourceRequests[0].item} ({resourceRequests[0].createdAt})
        </p>
      ) : null}

      <Modal open={open} title="Request More Resources" onClose={() => setOpen(false)}>
        <div className="space-y-3">
          <label className="block text-[12px] font-medium text-[#334155]">
            Item
            <select
              value={item}
              onChange={(event) => setItem(event.target.value)}
              className="mt-1.5 w-full rounded-md border border-[#E5E7EB] bg-white px-3 py-2 text-[13px]"
            >
              {inventory.map((row) => (
                <option key={row.id}>{row.item}</option>
              ))}
            </select>
          </label>
          <label className="block text-[12px] font-medium text-[#334155]">
            Quantity
            <input
              type="number"
              min={1}
              value={quantity}
              onChange={(event) => setQuantity(Number(event.target.value))}
              className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
            />
          </label>
          <label className="block text-[12px] font-medium text-[#334155]">
            Notes
            <textarea
              value={notes}
              onChange={(event) => setNotes(event.target.value)}
              rows={3}
              className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
              placeholder="Delivery location or urgency"
            />
          </label>
          {error ? <p className="text-[12px] text-[#DC2626]">{error}</p> : null}
          <div className="flex justify-end gap-2 pt-2">
            <Button variant="secondary" onClick={() => setOpen(false)}>
              Cancel
            </Button>
            <Button onClick={submit}>Submit Request</Button>
          </div>
        </div>
      </Modal>
    </div>
  )
}

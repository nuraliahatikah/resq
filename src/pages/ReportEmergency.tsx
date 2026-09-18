import { useState, type FormEvent } from 'react'
import { Button } from '../components/Button'
import { MapPanel } from '../components/MapPanel'
import { useApp } from '../context/AppContext'
import { klCenter, predictions } from '../data/mockData'
import type { DisasterType, MapLayers } from '../types'

const disasterTypes: DisasterType[] = ['Flood', 'Flash Flood', 'Landslide', 'Storm', 'Other']

export default function ReportEmergency() {
  const { addReport } = useApp()
  const [fullName, setFullName] = useState('')
  const [phone, setPhone] = useState('')
  const [location, setLocation] = useState('')
  const [disasterType, setDisasterType] = useState<DisasterType>('Flood')
  const [description, setDescription] = useState('')
  const [fileName, setFileName] = useState('')
  const [coords, setCoords] = useState<[number, number]>(klCenter)
  const [errors, setErrors] = useState<string>('')
  const [layers] = useState<MapLayers>({ heatmap: true, ngos: false, shelters: false })

  function submit(event: FormEvent) {
    event.preventDefault()
    if (!fullName.trim() || !phone.trim() || !location.trim() || !description.trim()) {
      setErrors('Please complete all required fields.')
      return
    }
    setErrors('')
    addReport({
      fullName: fullName.trim(),
      phone: phone.trim(),
      location: location.trim(),
      disasterType,
      description: description.trim(),
      latitude: coords[0],
      longitude: coords[1],
    })
    setFullName('')
    setPhone('')
    setLocation('')
    setDescription('')
    setFileName('')
  }

  return (
    <div className="flex-1 px-5 py-6 lg:px-8">
      <div className="mb-5 flex items-center justify-end">
        <div className="hidden items-center gap-2 rounded-full border border-gray-100 bg-white px-3 py-1.5 text-[12px] lg:flex">
          <span className="h-6 w-6 rounded-full bg-[#DBEAFE]" />
          NGO Malaysia
        </div>
      </div>
      <h1 className="text-[22px] font-semibold text-[#101936]">Report Emergency</h1>
      <p className="mb-5 text-[13px] text-[#64748B]">Please provide accurate information</p>

      <div className="grid gap-5 lg:grid-cols-[1.1fr_0.9fr]">
        <form onSubmit={submit} className="rounded-xl border border-gray-100 bg-white p-5 shadow-sm">
          <div className="grid gap-4 sm:grid-cols-2">
            <label className="text-[12px] font-medium text-[#334155]">
              Full Name
              <input
                value={fullName}
                onChange={(event) => setFullName(event.target.value)}
                placeholder="Enter your name"
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
              />
            </label>
            <label className="text-[12px] font-medium text-[#334155]">
              Phone Number
              <input
                value={phone}
                onChange={(event) => setPhone(event.target.value)}
                placeholder="Enter your phone number"
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
              />
            </label>
            <label className="text-[12px] font-medium text-[#334155]">
              Location
              <input
                value={location}
                onChange={(event) => setLocation(event.target.value)}
                placeholder="Enter location"
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
              />
            </label>
            <label className="text-[12px] font-medium text-[#334155]">
              Disaster Type
              <select
                value={disasterType}
                onChange={(event) => setDisasterType(event.target.value as DisasterType)}
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] bg-white px-3 py-2 text-[13px]"
              >
                {disasterTypes.map((type) => (
                  <option key={type}>{type}</option>
                ))}
              </select>
            </label>
          </div>
          <label className="mt-4 block text-[12px] font-medium text-[#334155]">
            Description
            <textarea
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              rows={4}
              placeholder="Describe the incident"
              className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
            />
          </label>
          <label className="mt-4 block text-[12px] font-medium text-[#334155]">
            Upload Photo / Video
            <input
              type="file"
              accept="image/*,video/*"
              className="mt-1.5 block w-full text-[12px] text-[#64748B]"
              onChange={(event) => setFileName(event.target.files?.[0]?.name ?? '')}
            />
            {fileName ? <span className="text-[11px] text-[#1769E8]">{fileName}</span> : null}
          </label>
          {errors ? <p className="mt-3 text-[12px] text-[#DC2626]">{errors}</p> : null}
          <Button type="submit" className="mt-5 w-full sm:w-auto">
            Submit Report
          </Button>
        </form>

        <div className="rounded-xl border border-gray-100 bg-white p-3 shadow-sm">
          <div className="h-[340px]">
            <MapPanel
              predictions={predictions}
              layers={layers}
              marker={coords}
              onMapClick={(lat, lng) => setCoords([lat, lng])}
              zoom={7}
              className="h-full"
            />
          </div>
          <div className="mt-3 grid grid-cols-2 gap-3 px-2 pb-2 text-[12px] text-[#475569]">
            <p>
              Latitude: <span className="font-medium text-[#101936]">{coords[0].toFixed(4)}° N</span>
            </p>
            <p>
              Longitude: <span className="font-medium text-[#101936]">{coords[1].toFixed(4)}° E</span>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

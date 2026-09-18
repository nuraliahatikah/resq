export default function About() {
  return (
    <div className="mx-auto max-w-3xl px-5 py-12 lg:px-8">
      <h1 className="text-[26px] font-bold text-[#0B1B3F]">About Us</h1>
      <p className="mt-4 text-[14px] leading-7 text-[#475569]">
        RESQ is a crisis and disaster management web application designed to support NGOs in Malaysia through
        flood-risk prediction, emergency reporting, volunteer coordination, geospatial visualisation and humanitarian
        resource management.
      </p>
      <p className="mt-4 text-[14px] leading-7 text-[#475569]">
        The platform presents Random Forest flood-risk classifications as map hotspots so coordinators can allocate
        boats, food packs and volunteers before conditions worsen. Predictions shown in this prototype come from a mock
        ML service and can later be replaced with a live model API.
      </p>
    </div>
  )
}

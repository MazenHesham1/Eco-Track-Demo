import ActivitiesTable from '@/components/ActivitiesTable';
import { activitiesData } from '@/data/mockData';

export default function ActivitiesSection() {
  return (
    <section className="py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <ActivitiesTable data={activitiesData} />
      </div>
    </section>
  );
}

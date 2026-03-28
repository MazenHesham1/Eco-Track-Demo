import Navbar from '@/components/Navbar';
import HeroSection from '@/sections/HeroSection';
import MetricsSection from '@/sections/MetricsSection';
import ChartsSection from '@/sections/ChartsSection';
import ActivitiesSection from '@/sections/ActivitiesSection';
import Footer from '@/components/Footer';
import './App.css';

function App() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />
      <main>
        <HeroSection />
        <MetricsSection />
        <ChartsSection />
        <ActivitiesSection />
      </main>
      <Footer />
    </div>
  );
}

export default App;

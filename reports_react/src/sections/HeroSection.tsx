import { motion } from 'framer-motion';

export default function HeroSection() {
  return (
    <section className="pt-24 pb-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl mx-auto text-center">
        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.2, ease: [0.4, 0, 0.2, 1] }}
          className="text-3xl sm:text-4xl font-bold text-gray-900 mb-4"
        >
          Waste Management Reports
        </motion.h1>
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.3, ease: [0.4, 0, 0.2, 1] }}
          className="text-base text-gray-500 max-w-2xl mx-auto"
        >
          Detailed insights into our waste collection progress and recycling efforts,
          helping us build a greener future.
        </motion.p>
      </div>
    </section>
  );
}

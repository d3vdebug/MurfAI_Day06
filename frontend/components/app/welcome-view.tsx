import { Button } from '@/components/livekit/button';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/livekit/select';
import { Shield, AlertTriangle, TrendingDown, Users, Zap, ArrowRight, CheckCircle, Phone } from 'lucide-react';
import { useSession } from '@/components/app/session-provider';
import { motion } from 'motion/react';

interface WelcomeViewProps {
  startButtonText?: string;
  onStartCall: (mode: string) => void;
}





export const WelcomeView = ({
  startButtonText,
  onStartCall,
  ref,
}: React.ComponentProps<'div'> & WelcomeViewProps) => {
  return (
    <div ref={ref} className="relative">
      {/* Subtle Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-green-50/30 via-transparent to-green-100/20"></div>
      <div className="absolute top-1/4 right-1/4 w-64 h-64 bg-gradient-to-br from-green-500/5 to-green-600/5 rounded-full blur-3xl"></div>
      <div className="absolute bottom-1/4 left-1/4 w-48 h-48 bg-gradient-to-tr from-green-400/5 to-green-500/5 rounded-full blur-2xl"></div>

      {/* Hero Section */}
      <section className="py-20 bg-transparent flex items-center justify-center relative z-10">
        <div className="container mx-auto px-8">
          <div className="max-w-4xl mx-auto text-center">
            
            {/* Professional Content Layout */}
            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, ease: "easeOut" }}
              className="space-y-8"
            >
              {/* Status Badge */}
              <div className="inline-flex items-center gap-2 bg-amber-50 text-amber-700 px-4 py-2 rounded-full text-sm font-medium border border-amber-200/50">
                <div className="w-2 h-2 bg-orange-500 rounded-full animate-pulse"></div>
                Real-Time Fraud Detection
              </div>

              {/* Main Headline */}
              <div className="space-y-3">
                <h1 className="text-5xl md:text-6xl font-bold text-gray-900 tracking-tight">
                  <span className="block text-green-700">Indian Bank</span>
                  <span className="block text-orange-700">Fraud Detection Agent</span>
                </h1>
                
                <p className="text-xl text-gray-600 leading-relaxed max-w-2xl mx-auto font-light">
                  Secure your banking operations with AI-powered fraud detection that monitors transactions, 
                  identifies suspicious patterns, and protects customer assets in real-time.
                </p>
              </div>

              {/* Key Features */}
              <div className="flex flex-col sm:flex-row gap-3 justify-center items-center max-w-2xl mx-auto">
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">Real-Time Monitoring</span>
                </div>
                <div className="hidden sm:block w-1 h-1 bg-gray-400 rounded-full"></div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">Risk Assessment</span>
                </div>
                <div className="hidden sm:block w-1 h-1 bg-gray-400 rounded-full"></div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">Fraud Prevention</span>
                </div>
              </div>

              {/* Call to Action */}
              <div className="flex flex-col sm:flex-row gap-3 justify-center pt-1">
                <Button 
                  onClick={() => onStartCall('learn')}
                  className="bg-blue-700 hover:bg-blue-800 text-white px-8 py-6 rounded-lg font-semibold text-base shadow-lg hover:shadow-xl transition-all duration-300 group"
                >
                Connect Agent
                <Zap className="ml-2 size-4" />
                </Button>    
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-10 bg-transparent relative z-10">
        <div className="container mx-auto px-8">
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 max-w-6xl mx-auto">
            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 1.2 }}
              className="bg-gradient-to-br from-blue-50 via-white to-blue-100 p-8 rounded-2xl border border-blue-200/50 hover:shadow-xl transition-all duration-500 group relative overflow-hidden"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <div className="relative z-10">
                <div className="bg-blue-700 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <Shield className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Transaction Analysis</h3>
                <p className="text-gray-600 leading-relaxed">
                  Advanced AI monitors every transaction in real-time, analyzing patterns and detecting suspicious activities before they cause harm.
                </p>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 1.4 }}
              className="bg-gradient-to-br from-amber-50 via-white to-orange-100 p-8 rounded-2xl border border-amber-200/50 hover:shadow-xl transition-all duration-500 group relative overflow-hidden"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-amber-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <div className="relative z-10">
                <div className="bg-amber-600 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <AlertTriangle className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Risk Scoring</h3>
                <p className="text-gray-600 leading-relaxed">
                  Intelligent risk assessment algorithms evaluate transactions and user behavior to assign accurate fraud risk scores in milliseconds.
                </p>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 1.6 }}
              className="bg-gradient-to-br from-green-50 via-white to-emerald-100 p-8 rounded-2xl border border-green-200/50 hover:shadow-xl transition-all duration-500 group relative overflow-hidden"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-green-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <div className="relative z-10">
                <div className="bg-green-600 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <TrendingDown className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Fraud Prevention</h3>
                <p className="text-gray-600 leading-relaxed">
                  Proactive fraud prevention measures automatically block suspicious transactions and alert security teams before losses occur.
                </p>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Help link */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.5, duration: 0.6 }}
        className="fixed bottom-6 left-0 flex w-full items-center justify-center z-50"
      >
        <div className="bg-white rounded-lg px-6 py-3 shadow-lg border border-gray-200">
          <p className="text-gray-600 text-sm">
            Need help with fraud detection?{' '}
            <a
              target="_blank"
              rel="noopener noreferrer"
              href="https://docs.livekit.io/agents/start/voice-ai/"
              className="text-blue-700 hover:text-blue-800 font-medium transition-colors"
            >
              Security Guidelines
            </a>
          </p>
        </div>
      </motion.div>
    </div>
  );
};

import { Button } from '@/components/livekit/button';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/livekit/select';
import { Headphones, MessageSquare, TrendingUp, Users, Zap, ArrowRight, CheckCircle, Phone } from 'lucide-react';
import { useSession } from '@/components/app/session-provider';
import { motion } from 'motion/react';








export const WelcomeView = ({
  startButtonText,
  onStartCall,
  ref,
}: React.ComponentProps<'div'> & WelcomeViewProps) => {
  return (
    <div ref={ref} className="relative">
      {/* Subtle Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-blue-50/30 via-transparent to-blue-100/20"></div>
      <div className="absolute top-1/4 right-1/4 w-64 h-64 bg-gradient-to-br from-blue-500/5 to-blue-600/5 rounded-full blur-3xl"></div>
      <div className="absolute bottom-1/4 left-1/4 w-48 h-48 bg-gradient-to-tr from-blue-400/5 to-blue-500/5 rounded-full blur-2xl"></div>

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
              <div className="inline-flex items-center gap-2 bg-blue-50 text-blue-700 px-4 py-2 rounded-full text-sm font-medium border border-blue-200/50">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                AI-Powered Sales Assistant
              </div>

              {/* Main Headline */}
              <div className="space-y-3">
                <h1 className="text-5xl md:text-6xl font-bold text-gray-900 tracking-tight">
                  <span className="block">RazorPay</span>
                  <span className="block text-blue-600">SDR Agent</span>
                </h1>
                
                <p className="text-xl text-gray-600 leading-relaxed max-w-2xl mx-auto font-light">
                  Transform your sales process with intelligent automation that understands your customers, 
                  qualifies leads, and drives conversions.
                </p>
              </div>

              {/* Key Features */}
              <div className="flex flex-col sm:flex-row gap-3 justify-center items-center max-w-2xl mx-auto">
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">24/7 Lead Qualification</span>
                </div>
                <div className="hidden sm:block w-1 h-1 bg-gray-400 rounded-full"></div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">Smart Conversations</span>
                </div>
                <div className="hidden sm:block w-1 h-1 bg-gray-400 rounded-full"></div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="size-5 text-green-600" />
                  <span className="font-medium">CRM Integration</span>
                </div>
              </div>

              {/* Call to Action */}
              <div className="flex flex-col sm:flex-row gap-3 justify-center pt-1">
                <Button 
                  onClick={() => onStartCall('learn')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-6 rounded-lg font-semibold text-base shadow-lg hover:shadow-xl transition-all duration-300 group"
                >
                Call SDR Agent
                <Phone className="ml-2 size-4" />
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
                <div className="bg-blue-600 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <MessageSquare className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Smart Conversations</h3>
                <p className="text-gray-600 leading-relaxed">
                  AI-powered natural language processing understands customer intent and responds intelligently to drive sales forward.
                </p>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 1.4 }}
              className="bg-gradient-to-br from-blue-50 via-white to-blue-100 p-8 rounded-2xl border border-blue-200/50 hover:shadow-xl transition-all duration-500 group relative overflow-hidden"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <div className="relative z-10">
                <div className="bg-blue-600 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <TrendingUp className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Performance Analytics</h3>
                <p className="text-gray-600 leading-relaxed">
                  Track conversations, analyze performance metrics, and optimize your sales process with detailed insights.
                </p>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: 1.6 }}
              className="bg-gradient-to-br from-blue-50 via-white to-blue-100 p-8 rounded-2xl border border-blue-200/50 hover:shadow-xl transition-all duration-500 group relative overflow-hidden"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <div className="relative z-10">
                <div className="bg-blue-600 p-3 rounded-xl w-fit mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg">
                  <Users className="size-6 text-white" />
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">Lead Management</h3>
                <p className="text-gray-600 leading-relaxed">
                  Automatically qualify, score, and route leads to the right sales representatives based on priority and fit.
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
            Need help getting started?{' '}
            <a
              target="_blank"
              rel="noopener noreferrer"
              href="https://docs.livekit.io/agents/start/voice-ai/"
              className="text-blue-600 hover:text-blue-700 font-medium transition-colors"
            >
              View Documentation
            </a>
          </p>
        </div>
      </motion.div>
    </div>
  );
};

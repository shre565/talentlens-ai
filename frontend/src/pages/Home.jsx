import { Link } from 'react-router-dom'
import { Search, MessageSquare, BarChart3, FileText, ArrowRight } from 'lucide-react'

function Home() {
  const features = [
    {
      title: 'Smart Profile Search',
      description: 'Search professionals by name and company using AI-powered search.',
      icon: Search,
      path: '/search',
      color: 'bg-blue-50 text-blue-600'
    },
    {
      title: 'AI Chat Search',
      description: 'Use natural language to find talent. Just ask!',
      icon: MessageSquare,
      path: '/chat',
      color: 'bg-green-50 text-green-600'
    },
    {
      title: 'Company Insights',
      description: 'Analyze talent distribution and skills across companies.',
      icon: BarChart3,
      path: '/dashboard',
      color: 'bg-purple-50 text-purple-600'
    },
    {
      title: 'Resume Matcher',
      description: 'Upload a resume and find similar professionals.',
      icon: FileText,
      path: '/resume-match',
      color: 'bg-orange-50 text-orange-600'
    }
  ]

  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <div className="text-center py-12">
        <h1 className="text-4xl md:text-6xl font-bold text-gray-900 mb-6">
          Discover Talent with{' '}
          <span className="text-primary-600">AI Intelligence</span>
        </h1>
        <p className="text-xl text-gray-600 max-w-2xl mx-auto mb-8">
          TalentLens AI helps you find the right professionals using advanced AI search, 
          skill extraction, and semantic matching.
        </p>
        <Link
          to="/search"
          className="inline-flex items-center space-x-2 bg-primary-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-primary-700 transition-colors"
        >
          <span>Start Searching</span>
          <ArrowRight className="w-5 h-5" />
        </Link>
      </div>

      {/* Features Grid */}
      <div className="grid md:grid-cols-2 gap-6">
        {features.map((feature) => {
          const Icon = feature.icon
          return (
            <Link
              key={feature.path}
              to={feature.path}
              className="bg-white p-6 rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow"
            >
              <div className="flex items-start space-x-4">
                <div className={`p-3 rounded-lg ${feature.color}`}>
                  <Icon className="w-6 h-6" />
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">
                    {feature.title}
                  </h3>
                  <p className="text-gray-600">{feature.description}</p>
                </div>
              </div>
            </Link>
          )
        })}
      </div>
    </div>
  )
}

export default Home


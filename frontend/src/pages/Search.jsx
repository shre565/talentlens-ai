import { useState } from 'react'
import { Search as SearchIcon, Loader2, ExternalLink, User, Building2, Lightbulb } from 'lucide-react'
import { searchProfiles } from '../services/api'

function Search() {
  const [name, setName] = useState('')
  const [company, setCompany] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSearch = async (e) => {
    e.preventDefault()
    if (!name.trim()) return
    
    setLoading(true)
    setError(null)
    try {
      const data = await searchProfiles(name, company)
      setResults(data)
    } catch (err) {
      setError('Failed to search profiles. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Smart Profile Search</h1>
        <p className="text-gray-600">Search professionals by name and company</p>
      </div>

      <form onSubmit={handleSearch} className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
        <div className="flex flex-col md:flex-row gap-4">
          <div className="flex-1">
            <label className="block text-sm font-medium text-gray-700 mb-1">Name</label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="e.g., Rahul"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
          <div className="flex-1">
            <label className="block text-sm font-medium text-gray-700 mb-1">Company (optional)</label>
            <input
              type="text"
              value={company}
              onChange={(e) => setCompany(e.target.value)}
              placeholder="e.g., Google"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
          <div className="flex items-end">
            <button
              type="submit"
              disabled={loading || !name.trim()}
              className="w-full md:w-auto flex items-center justify-center space-x-2 bg-primary-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              {loading ? (
                <Loader2 className="w-5 h-5 animate-spin" />
              ) : (
                <>
                  <SearchIcon className="w-5 h-5" />
                  <span>Search</span>
                </>
              )}
            </button>
          </div>
        </div>
      </form>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
          {error}
        </div>
      )}

      {results && (
        <div className="space-y-6">
          {results.filtered_results && results.filtered_results.length > 0 && (
            <div>
              <h2 className="text-xl font-semibold text-gray-900 mb-4 flex items-center">
                <Lightbulb className="w-5 h-5 mr-2 text-yellow-500" />
                AI Curated Results
              </h2>
              <div className="grid gap-4">
                {results.filtered_results.map((result, index) => (
                  <a
                    key={index}
                    href={result.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="bg-white p-4 rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow"
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center space-x-2 mb-1">
                          <User className="w-4 h-4 text-primary-600" />
                          <h3 className="font-semibold text-gray-900">{result.extracted_info?.name || 'Unknown'}</h3>
                        </div>
                        <p className="text-primary-600 text-sm mb-2">{result.title}</p>
                        {result.extracted_info?.company && (
                          <div className="flex items-center space-x-1 text-gray-600 text-sm">
                            <Building2 className="w-3 h-3" />
                            <span>{result.extracted_info.company}</span>
                          </div>
                        )}
                      </div>
                      <ExternalLink className="w-5 h-5 text-gray-400" />
                    </div>
                  </a>
                ))}
              </div>
            </div>
          )}

          {results.all_results && results.all_results.length > 0 && (
            <div>
              <h2 className="text-xl font-semibold text-gray-900 mb-4">All Results</h2>
              <div className="grid gap-4">
                {results.all_results.map((result, index) => (
                  <a
                    key={index}
                    href={result.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="bg-white p-4 rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow"
                  >
                    <h3 className="font-semibold text-gray-900 mb-1">{result.title}</h3>
                    <p className="text-primary-600 text-sm truncate">{result.link}</p>
                  </a>
                ))}
              </div>
            </div>
          )}

          {(!results.filtered_results || results.filtered_results.length === 0) && 
           (!results.all_results || results.all_results.length === 0) && (
            <div className="text-center text-gray-500 py-12">
              No results found. Try a different search.
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default Search


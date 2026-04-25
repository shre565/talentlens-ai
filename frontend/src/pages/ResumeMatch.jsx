import { useState } from 'react'
import { Upload, Loader2, FileText, User, ExternalLink } from 'lucide-react'
import { matchResume } from '../services/api'

function ResumeMatch() {
  const [resumeText, setResumeText] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!resumeText.trim()) return

    setLoading(true)
    setError(null)
    try {
      const data = await matchResume(resumeText)
      setResults(data)
    } catch (err) {
      setError('Failed to match resume. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleFileUpload = (e) => {
    const file = e.target.files[0]
    if (!file) return

    const reader = new FileReader()
    reader.onload = (event) => {
      setResumeText(event.target.result)
    }
    reader.readAsText(file)
  }

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">AI Resume Matcher</h1>
        <p className="text-gray-600">Upload or paste resume text to find similar professionals</p>
      </div>

      <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200 space-y-4">
        <div className="flex items-center space-x-4">
          <label className="flex items-center space-x-2 bg-primary-50 text-primary-700 px-4 py-2 rounded-lg cursor-pointer hover:bg-primary-100 transition-colors">
            <Upload className="w-5 h-5" />
            <span className="font-medium">Upload File</span>
            <input
              type="file"
              accept=".txt,.pdf,.doc,.docx"
              onChange={handleFileUpload}
              className="hidden"
            />
          </label>
          <span className="text-sm text-gray-500">or paste text below</span>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <textarea
            value={resumeText}
            onChange={(e) => setResumeText(e.target.value)}
            placeholder="Paste resume text here..."
            rows={10}
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent resize-none"
          />
          <div className="flex justify-end">
            <button
              type="submit"
              disabled={loading || !resumeText.trim()}
              className="flex items-center space-x-2 bg-primary-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              {loading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>Matching...</span>
                </>
              ) : (
                <>
                  <FileText className="w-5 h-5" />
                  <span>Find Matches</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
          {error}
        </div>
      )}

      {results && (
        <div className="space-y-4">
          <h2 className="text-xl font-semibold text-gray-900">Matching Professionals</h2>
          
          {results.matches && results.matches.length > 0 ? (
            <div className="grid gap-4">
              {results.matches.map((match, index) => (
                <a
                  key={index}
                  href={match.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="bg-white p-4 rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow"
                >
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-2 mb-1">
                        <User className="w-4 h-4 text-primary-600" />
                        <h3 className="font-semibold text-gray-900">{match.name || 'Unknown'}</h3>
                        <span className="text-sm text-green-600 font-medium">
                          {Math.round(match.similarity * 100)}% match
                        </span>
                      </div>
                      <p className="text-primary-600 text-sm mb-2">{match.title}</p>
                      <div className="flex flex-wrap gap-2">
                        {match.skills?.map((skill, i) => (
                          <span key={i} className="px-2 py-1 bg-primary-50 text-primary-700 text-xs rounded-full">
                            {skill}
                          </span>
                        ))}
                      </div>
                    </div>
                    <ExternalLink className="w-5 h-5 text-gray-400" />
                  </div>
                </a>
              ))}
            </div>
          ) : (
            <div className="text-center text-gray-500 py-12 bg-white rounded-xl border border-gray-200">
              No matches found. Try a different resume or search for profiles first.
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default ResumeMatch

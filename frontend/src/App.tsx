import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { ThemeProvider, createTheme } from '@mui/material/styles'
import CssBaseline from '@mui/material/CssBaseline'
import { QueryClient, QueryClientProvider } from 'react-query'

// Components (to be created)
import Layout from './components/Layout.tsx'
import Dashboard from './pages/Dashboard.tsx'
import Predictions from './pages/Predictions.tsx'
import MockTests from './pages/MockTests.tsx'
import Chatbot from './pages/Chatbot.tsx'
import Analytics from './pages/Analytics.tsx'
import Community from './pages/Community.tsx'
import Login from './pages/Login.tsx'

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
  },
})

const queryClient = new QueryClient()

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider theme={theme}>
        <CssBaseline />
        <Router>
          <Layout>
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/login" element={<Login />} />
              <Route path="/predictions" element={<Predictions />} />
              <Route path="/mock-tests" element={<MockTests />} />
              <Route path="/chatbot" element={<Chatbot />} />
              <Route path="/analytics" element={<Analytics />} />
              <Route path="/community" element={<Community />} />
            </Routes>
          </Layout>
        </Router>
      </ThemeProvider>
    </QueryClientProvider>
  )
}

export default App

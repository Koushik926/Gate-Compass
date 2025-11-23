import React, { useState, useEffect } from 'react';
import {
  Container,
  Paper,
  Typography,
  Box,
  TextField,
  Button,
  CircularProgress,
  Card,
  CardContent,
  Chip,
  IconButton,
  Divider,
  Grid,
} from '@mui/material';
import {
  Send as SendIcon,
  ThumbUp,
  ThumbDown,
  ContentCopy,
  Clear,
} from '@mui/icons-material';
import ReactMarkdown from 'react-markdown';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  sources?: any[];
  timestamp: Date;
}

interface Suggestion {
  category: string;
  questions: string[];
}

const Chatbot: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [loading, setLoading] = useState(false);
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);

  useEffect(() => {
    // Load suggestions
    const mockSuggestions: Suggestion[] = [
      {
        category: 'Algorithms',
        questions: [
          'Explain the difference between BFS and DFS',
          'How does Dijkstra\'s algorithm work?',
          'What is dynamic programming with examples?',
        ],
      },
      {
        category: 'Operating Systems',
        questions: [
          'What are the conditions for deadlock?',
          'Explain paging vs segmentation',
          'How does the banker\'s algorithm work?',
        ],
      },
    ];
    setSuggestions(mockSuggestions);

    // Welcome message
    setMessages([
      {
        role: 'assistant',
        content:
          'Hello! I\'m your GATE CSE preparation assistant. I can help you with concepts, doubts, and explanations from standard textbooks. Ask me anything!',
        timestamp: new Date(),
      },
    ]);
  }, []);

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return;

    const userMessage: Message = {
      role: 'user',
      content: inputValue,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue('');
    setLoading(true);

    try {
      const response = await fetch('/api/v1/chatbot/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: inputValue, include_sources: true }),
      });
      let data;
      try {
        data = await response.json();
      } catch (jsonError) {
        data = null;
      }
      if (!response.ok) {
        const errorMsg = data?.detail || data?.message || response.statusText || 'Failed to get answer';
        setMessages((prev) => [...prev, {
          role: 'assistant',
          content: `Error: ${errorMsg}`,
          timestamp: new Date(),
        }]);
        return;
      }
      const aiResponse: Message = {
        role: 'assistant',
        content: data.answer,
        sources: data.sources,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, aiResponse]);
    } catch (error) {
      setMessages((prev) => [...prev, {
        role: 'assistant',
        content: `Sorry, there was an error fetching the answer. ${error instanceof Error ? error.message : ''}`,
        timestamp: new Date(),
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const handleSuggestionClick = (question: string) => {
    setInputValue(question);
  };

  const copyToClipboard = (text: string) => {
    navigator.clipboard.writeText(text);
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        AI Chatbot - Doubt Solver
      </Typography>
      <Typography variant="body1" color="textSecondary" paragraph>
        Ask questions and get accurate answers backed by standard GATE textbooks
      </Typography>

      <Grid container spacing={3}>
        {/* Chat Area */}
        <Grid item xs={12} md={8}>
          <Paper elevation={3} sx={{ height: '70vh', display: 'flex', flexDirection: 'column' }}>
            {/* Messages */}
            <Box
              sx={{
                flexGrow: 1,
                overflowY: 'auto',
                p: 3,
                bgcolor: '#f5f5f5',
              }}
            >
              {messages.map((message, index) => (
                <Box
                  key={index}
                  sx={{
                    mb: 2,
                    display: 'flex',
                    justifyContent:
                      message.role === 'user' ? 'flex-end' : 'flex-start',
                  }}
                >
                  <Card
                    sx={{
                      maxWidth: '75%',
                      bgcolor:
                        message.role === 'user' ? 'primary.main' : 'white',
                      color: message.role === 'user' ? 'white' : 'inherit',
                    }}
                  >
                    <CardContent>
                      {message.role === 'assistant' ? (
                        <>
                          <ReactMarkdown>{message.content}</ReactMarkdown>
                          {message.sources && message.sources.length > 0 && (
                            <Box sx={{ mt: 2, pt: 2, borderTop: '1px solid #eee' }}>
                              <Typography variant="caption" color="textSecondary">
                                <strong>Sources:</strong>
                              </Typography>
                              {message.sources.map((source, idx) => (
                                <Typography
                                  key={idx}
                                  variant="caption"
                                  display="block"
                                  color="textSecondary"
                                >
                                  • {source.title} - {source.chapter}
                                </Typography>
                              ))}
                            </Box>
                          )}
                          <Box sx={{ mt: 1, display: 'flex', gap: 1 }}>
                            <IconButton
                              size="small"
                              onClick={() => copyToClipboard(message.content)}
                            >
                              <ContentCopy fontSize="small" />
                            </IconButton>
                            <IconButton size="small">
                              <ThumbUp fontSize="small" />
                            </IconButton>
                            <IconButton size="small">
                              <ThumbDown fontSize="small" />
                            </IconButton>
                          </Box>
                        </>
                      ) : (
                        <Typography>{message.content}</Typography>
                      )}
                    </CardContent>
                  </Card>
                </Box>
              ))}

              {loading && (
                <Box display="flex" justifyContent="flex-start" mb={2}>
                  <Card>
                    <CardContent>
                      <CircularProgress size={20} />
                      <Typography variant="caption" sx={{ ml: 2 }}>
                        Thinking...
                      </Typography>
                    </CardContent>
                  </Card>
                </Box>
              )}
            </Box>

            <Divider />

            {/* Input Area */}
            <Box sx={{ p: 2, bgcolor: 'white' }}>
              <Box display="flex" gap={1}>
                <TextField
                  fullWidth
                  multiline
                  maxRows={3}
                  placeholder="Ask a question about any GATE CSE topic..."
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  onKeyPress={handleKeyPress}
                  disabled={loading}
                />
                <Button
                  variant="contained"
                  onClick={handleSendMessage}
                  disabled={!inputValue.trim() || loading}
                  sx={{ minWidth: 100 }}
                >
                  <SendIcon />
                </Button>
              </Box>
            </Box>
          </Paper>
        </Grid>

        {/* Suggestions Sidebar */}
        <Grid item xs={12} md={4}>
          <Paper elevation={3} sx={{ p: 3, maxHeight: '70vh', overflowY: 'auto' }}>
            <Typography variant="h6" gutterBottom>
              Suggested Questions
            </Typography>

            {suggestions.map((category, index) => (
              <Box key={index} sx={{ mb: 3 }}>
                <Typography
                  variant="subtitle2"
                  color="primary"
                  gutterBottom
                  sx={{ fontWeight: 'bold' }}
                >
                  {category.category}
                </Typography>
                {category.questions.map((question, qIndex) => (
                  <Chip
                    key={qIndex}
                    label={question}
                    onClick={() => handleSuggestionClick(question)}
                    sx={{ m: 0.5, cursor: 'pointer' }}
                    variant="outlined"
                    size="small"
                  />
                ))}
              </Box>
            ))}

            <Divider sx={{ my: 2 }} />

            <Typography variant="subtitle2" gutterBottom>
              Quick Tips
            </Typography>
            <Typography variant="caption" color="textSecondary" display="block">
              • Ask specific questions for better answers
            </Typography>
            <Typography variant="caption" color="textSecondary" display="block">
              • All answers are backed by standard textbooks
            </Typography>
            <Typography variant="caption" color="textSecondary" display="block">
              • Use the feedback buttons to improve responses
            </Typography>
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
};

export default Chatbot;

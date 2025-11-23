import React, { useState } from 'react';
import {
  Container,
  Typography,
  Box,
  Paper,
  Grid,
  TextField,
  Button,
  List,
  ListItem,
  ListItemText,
  Divider,
  Chip,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
} from '@mui/material';

const initialQuestions = [
  {
    id: 1,
    user: 'Aspirant123',
    question: 'How to approach Process Synchronization for GATE?',
    answers: [
      { mentor: 'Mentor_Ravi', answer: 'Focus on Peterson’s algorithm, semaphores, and practice previous year questions.' },
    ],
    tags: ['Operating Systems', 'Mentorship'],
  },
  {
    id: 2,
    user: 'CS2025',
    question: 'Best books for Algorithms?',
    answers: [
      { mentor: 'Mentor_Anu', answer: 'Cormen (CLRS) and S. Dasgupta are highly recommended.' },
    ],
    tags: ['Algorithms', 'Books'],
  },
];

const initialLeaderboard = [
  { name: 'Aspirant123', points: 10 },
  { name: 'Mentor_Ravi', points: 25 },
  { name: 'Mentor_Anu', points: 20 },
  { name: 'CS2025', points: 8 },
];

const Community: React.FC = () => {
  const [questions, setQuestions] = useState(initialQuestions);
  const [newQuestion, setNewQuestion] = useState('');
  const [selectedQuestion, setSelectedQuestion] = useState<any>(null);
  const [answerText, setAnswerText] = useState('');
  const [answerDialogOpen, setAnswerDialogOpen] = useState(false);
  const [leaderboard, setLeaderboard] = useState(initialLeaderboard);

  // Helper to add points
  const addPoints = (name: string, pts: number) => {
    setLeaderboard((prev) => {
      const idx = prev.findIndex((l) => l.name === name);
      if (idx !== -1) {
        const updated = [...prev];
        updated[idx].points += pts;
        return updated.sort((a, b) => b.points - a.points);
      } else {
        return [...prev, { name, points: pts }].sort((a, b) => b.points - a.points);
      }
    });
  };

  const handleAskQuestion = () => {
    if (newQuestion.trim()) {
      setQuestions([
        ...questions,
        {
          id: questions.length + 1,
          user: 'You',
          question: newQuestion,
          answers: [],
          tags: ['General'],
        },
      ]);
      setNewQuestion('');
      addPoints('You', 2); // 2 points for asking
    }
  };

  const handleOpenAnswerDialog = (question: any) => {
    setSelectedQuestion(question);
    setAnswerDialogOpen(true);
    setAnswerText('');
  };

  const handleSubmitAnswer = () => {
    if (answerText.trim()) {
      setQuestions(
        questions.map((q) =>
          q.id === selectedQuestion.id
            ? {
                ...q,
                answers: [
                  ...q.answers,
                  { mentor: 'You (Mentor)', answer: answerText },
                ],
              }
            : q
        )
      );
      setAnswerDialogOpen(false);
      setAnswerText('');
      setSelectedQuestion(null);
      addPoints('You (Mentor)', 5); // 5 points for answering
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        Community, Mentorship & Doubt Clearing
      </Typography>
      <Typography variant="body1" color="textSecondary" paragraph>
        Ask questions, get mentorship, and clear your doubts with the GATE Compass community.
      </Typography>
      <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Ask a Doubt
        </Typography>
        <Box sx={{ display: 'flex', gap: 2 }}>
          <TextField
            fullWidth
            label="Type your question..."
            value={newQuestion}
            onChange={(e) => setNewQuestion(e.target.value)}
            variant="outlined"
          />
          <Button variant="contained" color="primary" onClick={handleAskQuestion}>
            Ask
          </Button>
        </Box>
      </Paper>
      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Recent Doubts & Answers
            </Typography>
            <List>
              {questions.map((q) => (
                <React.Fragment key={q.id}>
                  <ListItem alignItems="flex-start">
                    <ListItemText
                      primary={q.question}
                      secondary={
                        <>
                          <Typography variant="caption" color="textSecondary">
                            Asked by: {q.user}
                          </Typography>
                          <Box sx={{ mt: 1 }}>
                            {q.tags.map((tag, idx) => (
                              <Chip key={idx} label={tag} size="small" sx={{ mr: 1 }} />
                            ))}
                          </Box>
                          <Box sx={{ mt: 1 }}>
                            {q.answers.length > 0 ? (
                              q.answers.map((a, idx) => (
                                <Box key={idx} sx={{ mb: 1 }}>
                                  <Chip label={a.mentor} color="success" size="small" sx={{ mr: 1 }} />
                                  <Typography variant="body2" component="span">
                                    {a.answer}
                                  </Typography>
                                </Box>
                              ))
                            ) : (
                              <Typography variant="body2" color="textSecondary">
                                No answers yet.
                              </Typography>
                            )}
                          </Box>
                        </>
                      }
                    />
                    <Button variant="outlined" size="small" sx={{ ml: 2 }} onClick={() => handleOpenAnswerDialog(q)}>
                      Answer
                    </Button>
                  </ListItem>
                  <Divider />
                </React.Fragment>
              ))}
            </List>
          </Paper>
        </Grid>
        <Grid item xs={12} md={4}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Leaderboard & Top Mentors
            </Typography>
            <Box sx={{ mb: 2 }}>
              {leaderboard.slice(0, 5).map((entry, idx) => (
                <Box key={entry.name} sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
                  <Chip label={entry.name} color={idx === 0 ? 'success' : idx === 1 ? 'primary' : 'secondary'} sx={{ mr: 1 }} />
                  <Typography variant="body2">{entry.points} pts</Typography>
                </Box>
              ))}
            </Box>
            <Typography variant="body2" color="textSecondary">
              Earn points for asking and answering doubts. Top contributors are recognized as mentors!
            </Typography>
          </Paper>
        </Grid>
      </Grid>
      {/* Answer Dialog */}
      <Dialog open={answerDialogOpen} onClose={() => setAnswerDialogOpen(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Answer Doubt</DialogTitle>
        <DialogContent>
          <Typography variant="body1" gutterBottom>
            {selectedQuestion?.question}
          </Typography>
          <TextField
            fullWidth
            label="Your answer..."
            value={answerText}
            onChange={(e) => setAnswerText(e.target.value)}
            multiline
            minRows={3}
            variant="outlined"
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setAnswerDialogOpen(false)}>Cancel</Button>
          <Button variant="contained" onClick={handleSubmitAnswer}>Submit Answer</Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default Community;

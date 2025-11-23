import React, { useState } from 'react';
import { useQuery } from 'react-query';
import {
  Container,
  Typography,
  Box,
  Paper,
  Button,
  Grid,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  LinearProgress,
  Chip,
  Divider,
} from '@mui/material';

const fetchMockTests = async () => {
  const res = await fetch('/api/v1/mock-tests');
  if (!res.ok) throw new Error('Failed to fetch mock tests');
  return res.json();
};

const fetchSubjectStats = async () => {
  const res = await fetch('/api/v1/analytics/subjects');
  if (!res.ok) throw new Error('Failed to fetch subject stats');
  return res.json();
};

const fetchTopicDistribution = async () => {
  const res = await fetch('/api/v1/analytics/topics/distribution');
  if (!res.ok) throw new Error('Failed to fetch topic distribution');
  return res.json();
};

const fetchDifficultyAnalysis = async () => {
  const res = await fetch('/api/v1/analytics/difficulty/analysis');
  if (!res.ok) throw new Error('Failed to fetch difficulty analysis');
  return res.json();
};

const MockTests: React.FC = () => {
  // UI/UX enhancement states
  const [currentQuestionIdx, setCurrentQuestionIdx] = useState(0);
  const [reviewMode, setReviewMode] = useState(false);
  // State for test-taking flow
  const [testQuestions, setTestQuestions] = useState<any[]>([]);
  const [answers, setAnswers] = useState<{ [key: number]: string }>({});
  const [timer, setTimer] = useState<number>(0);
  const [testLoading, setTestLoading] = useState(false);
  const [testResult, setTestResult] = useState<any>(null);
  const [timerActive, setTimerActive] = useState(false);

  // Fetch questions for selected test
  const startTest = async (test: any) => {
    setTestLoading(true);
    setActiveTest(test);
    setTestOpen(true);
    setTestQuestions([]);
    setAnswers({});
    setTestResult(null);
    try {
      const res = await fetch(`/api/v1/mock-tests/${test.id}?include_questions=true`);
      const data = await res.json();
      setTestQuestions(data.questions || []);
      setTimer(data.duration_minutes ? data.duration_minutes * 60 : 180 * 60);
      setTimerActive(true);
    } catch (err) {
      setTestQuestions([]);
    } finally {
      setTestLoading(false);
    }
  };

  // Handle answer selection
  const handleSelect = (qid: number, opt: string) => {
    if (!testResult) {
      setAnswers((prev) => ({ ...prev, [qid]: opt }));
    }
  };

  // Handle test submit
  const handleSubmitTest = async () => {
    setTestLoading(true);
    setTimerActive(false);
    try {
      const res = await fetch('/api/v1/mock-tests/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          test_id: activeTest.id,
          answers,
          questions: testQuestions,
        }),
      });
      const result = await res.json();
      setTestResult(result);
    } catch (err) {
      setTestResult({ error: 'Failed to submit test.' });
    } finally {
      setTestLoading(false);
    }
  // Timer countdown effect
  React.useEffect(() => {
    if (!timerActive || testResult || !testOpen) return;
    if (timer <= 0) {
      setTimerActive(false);
      if (!testResult) handleSubmitTest();
      return;
    }
    const interval = setInterval(() => {
      setTimer((t) => t - 1);
    }, 1000);
    return () => clearInterval(interval);
  }, [timerActive, timer, testResult, testOpen]);
  };
  const [reviewOpen, setReviewOpen] = useState(false);
  const [selectedTest, setSelectedTest] = useState<any>(null);
  const [testOpen, setTestOpen] = useState(false);
  const [activeTest, setActiveTest] = useState<any>(null);
  const { data: mockTests, isLoading, error } = useQuery('mockTests', fetchMockTests);
  const { data: subjectStats } = useQuery('subjectStats', fetchSubjectStats);
  const { data: topicDistribution } = useQuery('topicDistribution', fetchTopicDistribution);
  const { data: difficultyAnalysis } = useQuery('difficultyAnalysis', fetchDifficultyAnalysis);

  const handleReview = (test: any) => {
    setSelectedTest(test);
    setReviewOpen(true);
  };

  const handleCloseReview = () => {
    setReviewOpen(false);
    setSelectedTest(null);
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        GATE Mock Tests
      </Typography>
      {isLoading ? (
        <Box sx={{ mt: 4, textAlign: 'center' }}>
          <LinearProgress />
          <Typography variant="body2" sx={{ mt: 2 }}>Loading mock tests...</Typography>
        </Box>
      ) : error ? (
        <Typography color="error">Failed to load mock tests.</Typography>
      ) : (
        <Box sx={{ mt: 2 }}>
          <Grid container spacing={3}>
            {mockTests && mockTests.map((test: any) => (
              <Grid item xs={12} md={6} lg={4} key={test.id}>
                <Paper elevation={3} sx={{ p: 3, position: 'relative' }}>
                  <Typography variant="h6">{test.test_name || test.title}</Typography>
                  <Box sx={{ mt: 1, mb: 1 }}>
                    {test.attempted ? (
                      <Chip label={`Score: ${test.score}`} color="success" />
                    ) : (
                      <Chip label="Not Attempted" color="warning" />
                    )}
                  </Box>
                  <Box sx={{ mb: 2 }}>
                    {test.attempted && typeof test.score === 'number' && (
                      <LinearProgress variant="determinate" value={test.score} sx={{ height: 8, borderRadius: 4 }} />
                    )}
                  </Box>
                  <Button
                    variant="contained"
                    color={test.attempted ? 'secondary' : 'primary'}
                    onClick={() =>
                      test.attempted ? handleReview(test) : startTest(test)
                    }
                    sx={{ mt: 1 }}
                  >
                    {test.attempted ? 'Review' : 'Start Test'}
                  </Button>
      {/* Test Taking Modal */}
      <Dialog open={testOpen} onClose={() => setTestOpen(false)} maxWidth="md" fullWidth>
        <DialogTitle>Mock Test: {activeTest?.test_name || activeTest?.title}</DialogTitle>
        <DialogContent>
          {testLoading ? (
            <Box sx={{ textAlign: 'center', py: 4 }}>
              <LinearProgress />
              <Typography>Loading test...</Typography>
            </Box>
          ) : testResult ? (
            <Box>
              {testResult.error ? (
                <Typography color="error">{testResult.error}</Typography>
              ) : (
                <>
                  <Typography variant="h6" gutterBottom>Test Submitted!</Typography>
                  <Box sx={{ mb: 2 }}>
                    <Chip label={`Score: ${testResult.score} / ${testResult.total_marks}`} color="success" sx={{ mr: 1 }} />
                    <Chip label={`Percentage: ${testResult.percentage}%`} color="primary" sx={{ mr: 1 }} />
                    <Chip label={`Correct: ${testResult.correct_answers}`} color="info" sx={{ mr: 1 }} />
                    <Chip label={`Incorrect: ${testResult.incorrect_answers}`} color="error" sx={{ mr: 1 }} />
                    <Chip label={`Unattempted: ${testResult.unattempted}`} color="warning" />
                  </Box>
                  <Divider sx={{ my: 2 }} />
                  {/* Advanced analytics breakdowns */}
                  <Typography variant="h6" gutterBottom>Advanced Analytics</Typography>
                  <Box sx={{ mb: 2 }}>
                    <Typography variant="body2" gutterBottom>
                      <strong>Subject-wise Performance:</strong>
                    </Typography>
                    {subjectStats && subjectStats.length > 0 ? (
                      <Grid container spacing={1}>
                        {subjectStats.map((s: any, idx: number) => (
                          <Grid item key={idx} xs={6} md={4}>
                            <Chip label={`${s.subject}: ${s.score}`} color={idx === 0 ? 'success' : idx === subjectStats.length - 1 ? 'error' : 'primary'} sx={{ mb: 1 }} />
                          </Grid>
                        ))}
                      </Grid>
                    ) : 'N/A'}
                  </Box>
                  <Box sx={{ mb: 2 }}>
                    <Typography variant="body2" gutterBottom>
                      <strong>Topic-wise Performance:</strong>
                    </Typography>
                    {topicDistribution && topicDistribution.topics ? (
                      <Grid container spacing={1}>
                        {topicDistribution.topics.map((t: any, idx: number) => (
                          <Grid item key={idx} xs={6} md={4}>
                            <Chip label={`${t.topic}: ${t.score || t.count || 'N/A'}`} color={idx < 2 ? 'info' : 'default'} sx={{ mb: 1 }} />
                          </Grid>
                        ))}
                      </Grid>
                    ) : 'N/A'}
                  </Box>
                  <Box sx={{ mb: 2 }}>
                    <Typography variant="body2" gutterBottom>
                      <strong>Difficulty-wise Analysis:</strong>
                    </Typography>
                    {difficultyAnalysis && difficultyAnalysis.analysis ? (
                      <Grid container spacing={1}>
                        {Object.entries(difficultyAnalysis.analysis).map(([level, val]: [string, any], idx: number) => (
                          <Grid item key={level} xs={6} md={4}>
                            <Chip label={`${level}: ${val}`} color={level === 'Hard' ? 'error' : level === 'Easy' ? 'success' : 'primary'} sx={{ mb: 1 }} />
                          </Grid>
                        ))}
                      </Grid>
                    ) : 'N/A'}
                  </Box>
                  <Divider sx={{ my: 2 }} />
                  <Typography variant="body2" gutterBottom>
                    <strong>Strengths:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[0].subject : 'N/A'}
                  </Typography>
                  <Typography variant="body2" gutterBottom color="error">
                    <strong>Weak Areas:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[subjectStats.length - 1].subject : 'N/A'}
                  </Typography>
                  <Typography variant="body2" gutterBottom>
                    <strong>Trending Topics:</strong> {topicDistribution && topicDistribution.topics ? topicDistribution.topics.slice(0, 2).map((t: any) => t.topic).join(', ') : 'N/A'}
                  </Typography>
                  <Typography variant="body2" gutterBottom>
                    <strong>Adaptive Recommendations:</strong> {difficultyAnalysis && difficultyAnalysis.recommendations ? difficultyAnalysis.recommendations.join(' ') : 'Review solutions for incorrect answers and check related topics in analytics.'}
                  </Typography>
                  <Divider sx={{ my: 2 }} />
                  <Typography variant="body2" gutterBottom>
                    <strong>Instant Feedback:</strong> {testResult.feedback ? testResult.feedback : 'Detailed feedback for each question will be shown here.'}
                  </Typography>
                  <Divider sx={{ my: 2 }} />
                  {/* Leaderboard and Peer Comparison */}
                  <Typography variant="h6" gutterBottom>Leaderboard & Peer Comparison</Typography>
                  <Box sx={{ mb: 2 }}>
                    {/* Example leaderboard data, replace with API integration */}
                    <Grid container spacing={1}>
                      <Grid item xs={12} md={6}>
                        <Typography variant="body2" gutterBottom><strong>Your Rank:</strong> {testResult.rank || 'N/A'}</Typography>
                        <Typography variant="body2" gutterBottom><strong>Top Scorer:</strong> {testResult.top_scorer || 'N/A'}</Typography>
                        <Typography variant="body2" gutterBottom><strong>Average Score:</strong> {testResult.avg_score || 'N/A'}</Typography>
                      </Grid>
                      <Grid item xs={12} md={6}>
                        <Typography variant="body2" gutterBottom><strong>Peer Comparison:</strong></Typography>
                        {testResult.peer_scores ? (
                          <ul>
                            {testResult.peer_scores.map((peer: any, idx: number) => (
                              <li key={idx}>{peer.name}: {peer.score}</li>
                            ))}
                          </ul>
                        ) : 'N/A'}
                      </Grid>
                    </Grid>
                  </Box>
                  <Divider sx={{ my: 2 }} />
                  {/* Discussion Section */}
                  <Typography variant="h6" gutterBottom>Discussion</Typography>
                  <Box sx={{ mb: 2 }}>
                    <Typography variant="body2" gutterBottom>
                      Join the discussion below to share strategies, doubts, and solutions with peers.
                    </Typography>
                    {/* Example discussion UI, replace with backend integration */}
                    <Paper sx={{ p: 2, mb: 1 }}>
                      <Typography variant="body2" color="textSecondary">User1: How did you solve Q3?</Typography>
                    </Paper>
                    <Paper sx={{ p: 2, mb: 1 }}>
                      <Typography variant="body2" color="textSecondary">User2: I used the shortcut formula for that topic.</Typography>
                    </Paper>
                    <Box sx={{ display: 'flex', gap: 1 }}>
                      <input type="text" placeholder="Type your comment..." style={{ flex: 1, padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }} />
                      <Button variant="contained" color="primary">Post</Button>
                    </Box>
                  </Box>
                </>
              )}
            </Box>
          ) : (
            <Box>
              <Typography variant="body2" color="textSecondary" gutterBottom>
                Time Remaining: {Math.floor(timer / 60)}:{(timer % 60).toString().padStart(2, '0')}
              </Typography>
              {testQuestions.length === 0 ? (
                <Typography>Loading questions...</Typography>
              ) : (
                <>
                  {/* Progress bar for question navigation */}
                  <LinearProgress variant="determinate" value={((currentQuestionIdx + 1) / testQuestions.length) * 100} sx={{ mb: 2 }} />
                  <Box sx={{ mb: 2, display: 'flex', justifyContent: 'center', gap: 1 }}>
                    {testQuestions.map((_, idx) => (
                      <Button
                        key={idx}
                        size="small"
                        variant={idx === currentQuestionIdx ? 'contained' : 'outlined'}
                        color={answers[testQuestions[idx].question_id] ? 'success' : 'primary'}
                        onClick={() => setCurrentQuestionIdx(idx)}
                        disabled={!!testResult}
                      >
                        {idx + 1}
                      </Button>
                    ))}
                  </Box>
                  {/* Show current question only */}
                  <Box key={testQuestions[currentQuestionIdx].question_id} sx={{ mb: 3, p: 2, border: '1px solid #eee', borderRadius: 2 }}>
                    <Typography variant="subtitle1">Q{currentQuestionIdx + 1}. {testQuestions[currentQuestionIdx].question_text}</Typography>
                    <Box sx={{ mt: 1 }}>
                      {Object.entries(testQuestions[currentQuestionIdx].options).map(([opt, text]) => (
                        <Button
                          key={opt}
                          variant={answers[testQuestions[currentQuestionIdx].question_id] === opt ? 'contained' : 'outlined'}
                          color="primary"
                          sx={{ mr: 1, mb: 1 }}
                          onClick={() => handleSelect(testQuestions[currentQuestionIdx].question_id, opt)}
                          disabled={!!testResult}
                        >
                          {opt}. {String(text)}
                        </Button>
                      ))}
                    </Box>
                  </Box>
                  {/* Review answers before submission */}
                  {!reviewMode && (
                    <Button variant="outlined" color="info" sx={{ mb: 2 }} onClick={() => setReviewMode(true)}>
                      Review All Answers
                    </Button>
                  )}
                  {reviewMode && (
                    <Box sx={{ mb: 2 }}>
                      <Typography variant="h6" gutterBottom>Review Your Answers</Typography>
                      {testQuestions.map((q, idx) => (
                        <Box key={q.question_id} sx={{ mb: 1, p: 1, border: '1px dashed #ccc', borderRadius: 1 }}>
                          <Typography variant="body2">Q{idx + 1}: {q.question_text}</Typography>
                          <Typography variant="body2" color={answers[q.question_id] ? 'success.main' : 'error.main'}>
                            Selected: {answers[q.question_id] ? `${answers[q.question_id]}. ${String(q.options[answers[q.question_id]])}` : 'Not Answered'}
                          </Typography>
                        </Box>
                      ))}
                      <Button variant="contained" color="primary" sx={{ mt: 2 }} onClick={() => setReviewMode(false)}>
                        Back to Test
                      </Button>
                    </Box>
                  )}
                </>
              )}
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setTestOpen(false)}>Cancel</Button>
          {!testResult && (
            <Button variant="contained" color="primary" onClick={handleSubmitTest} disabled={testLoading || testQuestions.length === 0}>
              Submit Test
            </Button>
          )}
        </DialogActions>
      </Dialog>
                  {test.date && (
                    <Typography variant="caption" sx={{ position: 'absolute', bottom: 8, right: 16 }}>
                      Attempted: {test.date}
                    </Typography>
                  )}
                </Paper>
              </Grid>
            ))}
          </Grid>
        </Box>
      )}
      {/* Review Modal */}
      <Dialog open={reviewOpen} onClose={handleCloseReview} maxWidth="md" fullWidth>
        <DialogTitle>Test Review: {selectedTest?.test_name || selectedTest?.title}</DialogTitle>
        <DialogContent>
          {selectedTest ? (
            <Box>
              <Typography variant="h6" gutterBottom>Performance Analytics</Typography>
              <Box sx={{ mb: 2 }}>
                <Chip label={`Score: ${selectedTest.score || 'N/A'}`} color="success" sx={{ mr: 1 }} />
                <Chip label={`Difficulty: ${selectedTest.difficulty_level || 'N/A'}`} color="info" sx={{ mr: 1 }} />
                <Chip label={`Total Questions: ${selectedTest.total_questions || 'N/A'}`} color="primary" />
              </Box>
              <Divider sx={{ my: 2 }} />
              {/* Dynamic strengths/weaknesses from subjectStats and topicDistribution */}
              <Typography variant="body2" gutterBottom>
                <strong>Strengths:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[0].subject : 'N/A'}
              </Typography>
              <Typography variant="body2" gutterBottom color="error">
                <strong>Weak Areas:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[subjectStats.length - 1].subject : 'N/A'}
              </Typography>
              {/* Adaptive feedback from difficultyAnalysis */}
              <Typography variant="body2" gutterBottom>
                <strong>Adaptive Feedback:</strong> {difficultyAnalysis && difficultyAnalysis.recommendations ? difficultyAnalysis.recommendations.join(' ') : 'Review solutions for incorrect answers and check related topics in analytics.'}
              </Typography>
              <Divider sx={{ my: 2 }} />
              {/* Top trending topics from topicDistribution */}
              <Typography variant="body2" gutterBottom>
                <strong>Trending Topics:</strong> {topicDistribution && topicDistribution.topics ? topicDistribution.topics.slice(0, 2).map((t: any) => t.topic).join(', ') : 'N/A'}
              </Typography>
              <Divider sx={{ my: 2 }} />
              <Typography variant="body2" gutterBottom>
                <strong>Review Solutions:</strong> (To be implemented: show per-question solutions and explanations)
              </Typography>
            </Box>
          ) : (
            <Typography variant="body1" gutterBottom>
              Review analytics and solutions will be shown here (to be implemented).
            </Typography>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseReview}>Close</Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default MockTests;
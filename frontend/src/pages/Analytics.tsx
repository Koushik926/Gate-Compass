import React from 'react';
import {
  Container,
  Typography,
  Box,
  Paper,
  Grid,
  Chip,
  LinearProgress,
  Divider,
} from '@mui/material';
import { useQuery } from 'react-query';

const fetchAnalytics = async () => {
  const res = await fetch('/api/v1/analytics/overview');
  if (!res.ok) throw new Error('Failed to fetch analytics');
  return res.json();
};

const fetchSubjectStats = async () => {
  const res = await fetch('/api/v1/analytics/subjects');
  if (!res.ok) throw new Error('Failed to fetch subject stats');
  return res.json();
};

const fetchDifficultyAnalysis = async () => {
  const res = await fetch('/api/v1/analytics/difficulty/analysis');
  if (!res.ok) throw new Error('Failed to fetch difficulty analysis');
  return res.json();
};

const Analytics: React.FC = () => {
  const { data, isLoading, error } = useQuery('analyticsOverview', fetchAnalytics);
  const { data: subjectStats } = useQuery('subjectStats', fetchSubjectStats);
  const { data: difficultyAnalysis } = useQuery('difficultyAnalysis', fetchDifficultyAnalysis);
  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        Analytics & Personalized Feedback
      </Typography>
      <Typography variant="body1" color="textSecondary" paragraph>
        Deep analysis of your GATE performance, strengths, weaknesses, and actionable recommendations.
      </Typography>
      {isLoading ? (
        <Box sx={{ mt: 4, textAlign: 'center' }}>
          <LinearProgress />
          <Typography variant="body2" sx={{ mt: 2 }}>Loading analytics...</Typography>
        </Box>
      ) : error ? (
        <Typography color="error">Failed to load analytics.</Typography>
      ) : (
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                Overall Stats
              </Typography>
              <Box sx={{ mb: 2 }}>
                <Typography variant="body2">Total Questions</Typography>
                <Chip label={data.total_stats?.total_questions || 0} color="primary" />
              </Box>
              <Box sx={{ mb: 2 }}>
                <Typography variant="body2">Total Subjects</Typography>
                <Chip label={data.total_stats?.total_subjects || 0} color="secondary" />
              </Box>
              <Box sx={{ mb: 2 }}>
                <Typography variant="body2">Total Topics</Typography>
                <Chip label={data.total_stats?.total_topics || 0} color="success" />
              </Box>
              <Divider sx={{ my: 2 }} />
              <Typography variant="body2">Years Analyzed</Typography>
              <Chip label={data.total_stats?.years_analyzed || 0} color="info" />
            </Paper>
          </Grid>
          <Grid item xs={12} md={6}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                Subject Distribution
              </Typography>
              {data.subject_distribution?.map((sub: any, idx: number) => (
                <Box key={idx} sx={{ mb: 2 }}>
                  <Typography variant="body2">{sub.subject}</Typography>
                  <LinearProgress variant="determinate" value={sub.percentage} sx={{ height: 8, borderRadius: 4 }} />
                  <Typography variant="caption">{sub.questions} questions ({sub.percentage}%)</Typography>
                </Box>
              ))}
            </Paper>
          </Grid>
          <Grid item xs={12} md={6}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                Difficulty Distribution
              </Typography>
              {data.difficulty_distribution && Object.entries(data.difficulty_distribution).map(([level, percent]: [string, any], idx: number) => (
                <Box key={idx} sx={{ mb: 2 }}>
                  <Typography variant="body2">{level.charAt(0).toUpperCase() + level.slice(1)}</Typography>
                  <LinearProgress variant="determinate" value={percent} sx={{ height: 8, borderRadius: 4 }} />
                  <Typography variant="caption">{percent}%</Typography>
                </Box>
              ))}
            </Paper>
          </Grid>
          <Grid item xs={12} md={6}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                Recent Activity
              </Typography>
              <Typography variant="body2">Mock Tests Generated: {data.recent_activity?.mock_tests_generated}</Typography>
              <Typography variant="body2">Chat Queries: {data.recent_activity?.chat_queries}</Typography>
              <Typography variant="body2">Predictions Updated: {data.recent_activity?.predictions_updated}</Typography>
            </Paper>
          </Grid>
          {/* Adaptive Feedback Section */}
          <Grid item xs={12} md={12}>
            <Paper elevation={3} sx={{ p: 3, mt: 2 }}>
              <Typography variant="h6" gutterBottom>
                Personalized Feedback & Recommendations
              </Typography>
              <Box sx={{ mb: 2 }}>
                <Typography variant="body2" color="success.main">
                  <strong>Strengths:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[0].subject : (data.subject_distribution?.[0]?.subject || 'N/A')}
                </Typography>
                <Typography variant="body2" color="error.main">
                  <strong>Weak Areas:</strong> {subjectStats && subjectStats.length > 0 ? subjectStats[subjectStats.length - 1].subject : (data.subject_distribution?.slice(-1)[0]?.subject || 'N/A')}
                </Typography>
              </Box>
              <Typography variant="body2">
                <strong>Actionable Tip:</strong> {difficultyAnalysis && difficultyAnalysis.recommendations ? difficultyAnalysis.recommendations.join(' ') : 'Focus on improving weak areas and maintain your strengths. Review recent trends and prioritize high-weightage topics.'}
              </Typography>
            </Paper>
          </Grid>
        </Grid>
      )}
    </Container>
  );
};

export default Analytics;

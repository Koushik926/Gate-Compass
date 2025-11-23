import React, { useState, useEffect } from 'react';
import {
  Container,
  Grid,
  Paper,
  Typography,
  Card,
  CardContent,
  Box,
  LinearProgress,
  Chip,
} from '@mui/material';
import {
  TrendingUp,
  Quiz,
  Chat,
  Analytics,
  School,
  EmojiEvents,
} from '@mui/icons-material';

interface DashboardStats {
  totalTests: number;
  averageScore: number;
  questionsAttempted: number;
  chatQueries: number;
  improvement: number;
}

const StatCard: React.FC<{
  title: string;
  value: string | number;
  icon: React.ReactNode;
  color: string;
  subtitle?: string;
}> = ({ title, value, icon, color, subtitle }) => (
  <Card elevation={3}>
    <CardContent>
      <Box display="flex" alignItems="center" justifyContent="space-between">
        <Box>
          <Typography color="textSecondary" variant="body2" gutterBottom>
            {title}
          </Typography>
          <Typography variant="h4" component="div" sx={{ color }}>
            {value}
          </Typography>
          {subtitle && (
            <Typography variant="caption" color="textSecondary">
              {subtitle}
            </Typography>
          )}
        </Box>
        <Box sx={{ color, opacity: 0.7 }}>{icon}</Box>
      </Box>
    </CardContent>
  </Card>
);

const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats>({
    totalTests: 0,
    averageScore: 0,
    questionsAttempted: 0,
    chatQueries: 0,
    improvement: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch dashboard stats
    const fetchStats = async () => {
      try {
        // Mock data for now
        setStats({
          totalTests: 12,
          averageScore: 68.5,
          questionsAttempted: 780,
          chatQueries: 156,
          improvement: 12.3,
        });
      } catch (error) {
        console.error('Error fetching dashboard stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  if (loading) {
    return (
      <Container maxWidth="lg" sx={{ mt: 4 }}>
        <LinearProgress />
      </Container>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom sx={{ mb: 3 }}>
        GATE Compass Dashboard
      </Typography>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Mock Tests Taken"
            value={stats.totalTests}
            icon={<Quiz fontSize="large" />}
            color="#1976d2"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Average Score"
            value={`${stats.averageScore}%`}
            icon={<EmojiEvents fontSize="large" />}
            color="#388e3c"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Questions Attempted"
            value={stats.questionsAttempted}
            icon={<School fontSize="large" />}
            color="#f57c00"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Improvement"
            value={`+${stats.improvement}%`}
            icon={<TrendingUp fontSize="large" />}
            color="#d32f2f"
            subtitle="Last 30 days"
          />
        </Grid>
      </Grid>

      {/* Recent Activity and Recommendations */}
      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Recent Activity
            </Typography>
            <Box sx={{ mt: 2 }}>
              {[
                {
                  action: 'Completed Mock Test #12',
                  score: '72%',
                  time: '2 hours ago',
                },
                {
                  action: 'Asked 5 questions to AI Chatbot',
                  score: 'OS & DBMS topics',
                  time: '5 hours ago',
                },
                {
                  action: 'Completed Mock Test #11',
                  score: '65%',
                  time: '1 day ago',
                },
                {
                  action: 'Viewed Predictions for 2025',
                  score: '3 high-priority topics',
                  time: '2 days ago',
                },
              ].map((activity, index) => (
                <Box
                  key={index}
                  sx={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    py: 1.5,
                    borderBottom:
                      index < 3 ? '1px solid rgba(0,0,0,0.1)' : 'none',
                  }}
                >
                  <Box>
                    <Typography variant="body1">{activity.action}</Typography>
                    <Typography variant="caption" color="textSecondary">
                      {activity.score}
                    </Typography>
                  </Box>
                  <Typography variant="caption" color="textSecondary">
                    {activity.time}
                  </Typography>
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} md={4}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              AI Recommendations
            </Typography>
            <Box sx={{ mt: 2 }}>
              {[
                {
                  topic: 'Process Synchronization',
                  priority: 'High',
                  color: 'error',
                },
                { topic: 'Normalization', priority: 'High', color: 'error' },
                {
                  topic: 'Graph Algorithms',
                  priority: 'Medium',
                  color: 'warning',
                },
                { topic: 'TCP/IP Protocol', priority: 'Medium', color: 'warning' },
              ].map((recommendation, index) => (
                <Box key={index} sx={{ mb: 2 }}>
                  <Box
                    display="flex"
                    justifyContent="space-between"
                    alignItems="center"
                  >
                    <Typography variant="body2">
                      {recommendation.topic}
                    </Typography>
                    <Chip
                      label={recommendation.priority}
                      color={recommendation.color as any}
                      size="small"
                    />
                  </Box>
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>

      {/* Performance Chart Placeholder */}
      <Paper elevation={3} sx={{ p: 3, mt: 3 }}>
        <Typography variant="h6" gutterBottom>
          Performance Trend
        </Typography>
        <Box
          sx={{
            height: 200,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            bgcolor: 'rgba(0,0,0,0.05)',
            borderRadius: 1,
          }}
        >
          <Typography variant="body2" color="textSecondary">
            Chart will be implemented with Recharts
          </Typography>
        </Box>
      </Paper>
    </Container>
  );
};

export default Dashboard;
